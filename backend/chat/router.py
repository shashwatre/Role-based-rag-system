"""
Chat router — handles the /api/chat endpoint.
Step 1: returns a dummy response.  Will be wired to the RAG pipeline later.
"""
from fastapi import APIRouter, HTTPException
from chat.schemas import ChatRequest, ChatResponse
from chat.service import get_chat_response

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Accept a user query + role and return an AI-generated answer 
    using Retrieval-Augmented Generation (RAG).
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    if not request.role.strip():
        raise HTTPException(status_code=400, detail="Role must be specified")

    try:
        response = await get_chat_response(request.query, request.role)
        return response
    except Exception as e:
        print(f"[chat/router] Error: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail="An error occurred while processing your request."
        )
