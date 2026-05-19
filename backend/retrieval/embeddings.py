"""
Embedding service — wraps sentence-transformers for reuse across the app.

The model is loaded lazily (on first call) so the app starts fast and
the heavy model load only happens when actually needed.
"""
from typing import Optional, List
from sentence_transformers import SentenceTransformer

from core.config import EMBEDDING_MODEL

# ── Module-level cache ───────────────────────────────────────────
_model: Optional[SentenceTransformer] = None


def _get_model() -> SentenceTransformer:
    """Load the embedding model once and cache it in memory."""
    global _model
    if _model is None:
        print(f"[embeddings] Loading model '{EMBEDDING_MODEL}'...")
        _model = SentenceTransformer(EMBEDDING_MODEL)
        print(f"[embeddings] Model loaded. Dimension: {_model.get_sentence_embedding_dimension()}")
    return _model


def embed_texts(texts: List[str]) -> List[List[float]]:
    """
    Generate embeddings for a list of text strings.

    Args:
        texts: List of strings to embed.

    Returns:
        List of embedding vectors (each is a list of floats).
    """
    model = _get_model()
    # encode returns a numpy array; convert to list for JSON/pickle compat
    embeddings = model.encode(texts, show_progress_bar=False)
    return embeddings.tolist()


def embed_query(query: str) -> List[float]:
    """
    Generate an embedding for a single query string.

    Convenience wrapper around embed_texts for search-time use.
    """
    return embed_texts([query])[0]


def get_embedding_dimension() -> int:
    """Return the dimensionality of the embedding vectors (e.g. 384)."""
    return _get_model().get_sentence_embedding_dimension()
