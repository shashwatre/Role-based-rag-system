"""
Pydantic schemas for the documents module.
"""
from pydantic import BaseModel


class UploadResponse(BaseModel):
    """Response returned after a successful file upload + processing."""
    message: str
    filename: str
    chunk_count: int
