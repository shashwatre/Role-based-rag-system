"""
Document processing service.

Handles:
  1. Saving uploaded files to local storage
  2. Extracting text from PDF (via PyMuPDF) and TXT files
  3. Chunking text into ~512-token segments with ~50-token overlap
"""
from typing import List
import os
import fitz  # PyMuPDF

from core.config import UPLOAD_DIR, CHUNK_SIZE, CHUNK_OVERLAP


# ── File Storage ─────────────────────────────────────────────────

def save_file(filename: str, content: bytes) -> str:
    """
    Save raw file bytes to the UPLOAD_DIR folder.
    Creates the folder if it doesn't exist.
    Returns the full path to the saved file.
    """
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    filepath = os.path.join(UPLOAD_DIR, filename)
    with open(filepath, "wb") as f:
        f.write(content)
    return filepath


# ── Text Extraction ──────────────────────────────────────────────

def extract_text(filepath: str) -> str:
    """
    Extract plain text from a file based on its extension.
    Supports: .pdf (via PyMuPDF) and .txt (direct read).
    """
    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".pdf":
        return _extract_pdf(filepath)
    elif ext == ".txt":
        return _extract_txt(filepath)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


def _extract_pdf(filepath: str) -> str:
    """Extract text from every page of a PDF using PyMuPDF."""
    text_parts = []
    with fitz.open(filepath) as doc:
        for page in doc:
            text_parts.append(page.get_text())
    return "\n".join(text_parts)


def _extract_txt(filepath: str) -> str:
    """Read a plain text file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


# ── Text Chunking ────────────────────────────────────────────────

def chunk_text(text: str) -> List[str]:
    """
    Split text into overlapping chunks of approximately CHUNK_SIZE tokens.

    Strategy:
      - We approximate 1 token ≈ 4 characters (standard rough estimate).
      - Each chunk is ~CHUNK_SIZE tokens with ~CHUNK_OVERLAP token overlap.
      - We split on whitespace boundaries to avoid cutting mid-word.

    Returns a list of chunk strings.
    """
    # Convert token counts to approximate character counts
    chars_per_chunk = CHUNK_SIZE * 4      # ~2048 chars
    overlap_chars = CHUNK_OVERLAP * 4     # ~200 chars

    # Clean up extra whitespace
    text = text.strip()
    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        # Determine the end of this chunk
        end = start + chars_per_chunk

        if end >= len(text):
            # Last chunk — take everything remaining
            chunks.append(text[start:].strip())
            break

        # Try to break at the last whitespace within the chunk window
        # to avoid splitting mid-word
        break_point = text.rfind(" ", start, end)
        if break_point == -1 or break_point <= start:
            # No whitespace found — hard cut (rare for natural text)
            break_point = end

        chunks.append(text[start:break_point].strip())

        # Advance start, stepping back by overlap_chars for context continuity
        start = break_point - overlap_chars

    # Filter out any empty chunks
    return [c for c in chunks if c]
