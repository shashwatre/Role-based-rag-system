"""
Pydantic schemas for the chat module.
"""
from typing import Optional
from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Incoming chat request from the frontend."""
    query: str
    role: Optional[str] = None


class Source(BaseModel):
    """A single source citation attached to an answer."""
    doc_title: str
    chunk_text: str


class ChatResponse(BaseModel):
    """Response returned by POST /api/chat."""
    answer: str
    sources: list[Source]
