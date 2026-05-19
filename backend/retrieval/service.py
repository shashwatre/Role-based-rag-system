"""
FAISS vector store + role-filtered retrieval service.

Responsibilities:
  - Maintain a FAISS index on disk (auto-create or load existing)
  - Store chunk metadata (text, filename, allowed_roles) alongside vectors
  - Add new document chunks (called from the upload pipeline)
  - Retrieve top-k role-filtered chunks for a query
"""
from typing import Optional, List, Dict
import os
import json
import numpy as np
import faiss

from core.config import FAISS_INDEX_DIR
from retrieval.embeddings import embed_texts, embed_query, get_embedding_dimension

# ── File paths for persistence ───────────────────────────────────
INDEX_FILE = os.path.join(FAISS_INDEX_DIR, "index.faiss")
METADATA_FILE = os.path.join(FAISS_INDEX_DIR, "metadata.json")

# ── Module-level state (loaded once, reused across requests) ─────
_index: Optional[faiss.IndexFlatIP] = None  # Inner-product index (cosine sim on normalised vecs)
_metadata: List[Dict] = []               # Parallel list: one dict per vector


# ─────────────────────────────────────────────────────────────────
# Index lifecycle: load / save / initialise
# ─────────────────────────────────────────────────────────────────

def _ensure_dir():
    """Create the FAISS index directory if it doesn't exist."""
    os.makedirs(FAISS_INDEX_DIR, exist_ok=True)


def _load_index():
    """
    Load existing FAISS index + metadata from disk, or create a new
    empty index if none exists.  Called lazily on first use.
    """
    global _index, _metadata

    _ensure_dir()

    if os.path.exists(INDEX_FILE) and os.path.exists(METADATA_FILE):
        # ── Load existing index ──────────────────────────────
        print("[retrieval] Loading existing FAISS index from disk...")
        _index = faiss.read_index(INDEX_FILE)

        with open(METADATA_FILE, "r", encoding="utf-8") as f:
            _metadata = json.load(f)

        print(f"[retrieval] Loaded index with {_index.ntotal} vectors.")
    else:
        # ── Create fresh index ───────────────────────────────
        dim = get_embedding_dimension()  # 384 for all-MiniLM-L6-v2
        _index = faiss.IndexFlatIP(dim)  # inner product (cosine on normalised vecs)
        _metadata = []
        print(f"[retrieval] Created new FAISS index (dim={dim}).")


def _save_index():
    """Persist the current index + metadata to disk."""
    _ensure_dir()
    faiss.write_index(_index, INDEX_FILE)
    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(_metadata, f, ensure_ascii=False)


def _get_index() -> faiss.IndexFlatIP:
    """Return the FAISS index, loading it from disk if needed."""
    if _index is None:
        _load_index()
    return _index


# ─────────────────────────────────────────────────────────────────
# Add documents
# ─────────────────────────────────────────────────────────────────

def add_chunks(
    chunks: List[str],
    filename: str,
    allowed_roles: Optional[List[str]] = None,
):
    """
    Embed a list of text chunks and add them to the FAISS index.

    Args:
        chunks:        List of text strings (already split by the chunker).
        filename:      Source filename for citation purposes.
        allowed_roles: Roles that may see these chunks.
                       Defaults to ALL roles if not specified.
    """
    from core.config import ROLES  # import here to avoid circular at module level

    if not chunks:
        return

    index = _get_index()

    # Default: all roles can see the chunks
    if allowed_roles is None:
        allowed_roles = [r["id"] for r in ROLES]

    # ── 1. Generate embeddings ────────────────────────────────
    vectors = embed_texts(chunks)
    vectors_np = np.array(vectors, dtype="float32")

    # Normalise vectors so inner-product == cosine similarity
    faiss.normalize_L2(vectors_np)

    # ── 2. Add to FAISS index ─────────────────────────────────
    index.add(vectors_np)

    # ── 3. Store parallel metadata ────────────────────────────
    for chunk in chunks:
        _metadata.append({
            "chunk_text": chunk,
            "filename": filename,
            "allowed_roles": allowed_roles,
        })

    # ── 4. Persist to disk ────────────────────────────────────
    _save_index()
    print(f"[retrieval] Added {len(chunks)} chunks from '{filename}'. Total vectors: {index.ntotal}")


# ─────────────────────────────────────────────────────────────────
# Retrieve (role-filtered semantic search)
# ─────────────────────────────────────────────────────────────────

def retrieve(query: str, role: str, top_k: int = 2) -> List[Dict]:
    """
    Find the most relevant chunks for a query, filtered by role.

    Steps:
      1. Embed the query string
      2. Search FAISS for the nearest vectors (fetch extra to allow filtering)
      3. Filter results where the user's role is in allowed_roles
      4. Return the top_k matching chunks with scores

    Args:
        query:  Natural-language question from the user.
        role:   User's role id (e.g. "backend_dev").
        top_k:  Number of results to return after filtering.

    Returns:
        List of dicts: [{chunk_text, filename, score}, ...]
    """
    index = _get_index()

    if index.ntotal == 0:
        return []

    # ── 1. Embed query ────────────────────────────────────────
    q_vec = np.array([embed_query(query)], dtype="float32")
    faiss.normalize_L2(q_vec)

    # ── 2. Search FAISS (fetch extra candidates for role filtering)
    search_k = min(top_k * 3, index.ntotal)  # over-fetch to compensate for filtered-out results
    scores, indices = index.search(q_vec, search_k)

    # ── 3. Filter by role + collect results ───────────────────
    results = []
    filtered_count = 0
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue  # FAISS returns -1 for empty slots
        meta = _metadata[idx]
        
        if role in meta["allowed_roles"]:
            results.append({
                "chunk_text": meta["chunk_text"],
                "filename": meta["filename"],
                "score": float(score),
            })
        else:
            filtered_count += 1

        if len(results) >= top_k:
            break

    if filtered_count > 0:
        print(f"[retrieval] Filtered out {filtered_count} chunks not allowed for role '{role}'.")

    return results
