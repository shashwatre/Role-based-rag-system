"""
Documents router — handles file uploads and processing securely.
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Form, Depends

from documents.schemas import UploadResponse
from documents.service import save_file, extract_text, chunk_text
from retrieval.service import add_chunks
from auth.dependencies import get_current_user
from auth.models import User

router = APIRouter(prefix="/api", tags=["documents"])

# Allowed file extensions
ALLOWED_EXTENSIONS = {".pdf", ".txt"}


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    allowed_roles: str = Form(None),  # Comma-separated roles e.g. "backend_dev,manager"
    current_user: User = Depends(get_current_user)
):
    """
    Upload a PDF or TXT file for processing. Securely protected using JWT.

    Steps:
      1. Validate file extension
      2. Save file to local storage
      3. Extract text content
      4. Chunk text into ~512-token segments
      5. Embed chunks and add to FAISS index with role restrictions
      6. Return chunk count
    """
    # ── 1. Validate extension ─────────────────────────────────
    filename = file.filename or "unnamed"
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}",
        )

    # ── 2. Save file locally ──────────────────────────────────
    content = await file.read()
    filepath = save_file(filename, content)

    # ── 3. Extract text ───────────────────────────────────────
    try:
        text = extract_text(filepath)
    except Exception as e:
        raise HTTPException(
            status_code=422,
            detail=f"Failed to extract text from '{filename}': {str(e)}",
        )

    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail=f"No text content found in '{filename}'.",
        )

    # ── 4. Chunk text ─────────────────────────────────────────
    chunks = chunk_text(text)

    # ── 5. Embed chunks and add to FAISS index ─────────────────
    # Process allowed_roles string into a list if provided
    roles_list = None
    if allowed_roles:
        roles_list = [r.strip() for r in allowed_roles.split(",") if r.strip()]

    add_chunks(
        chunks=chunks,
        filename=filename,
        allowed_roles=roles_list,
    )

    # ── 6. Return result ──────────────────────────────────────
    return UploadResponse(
        message="File processed successfully",
        filename=filename,
        chunk_count=len(chunks),
    )
