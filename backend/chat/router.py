"""
Chat router — handles the /api/chat endpoint securely.
"""
from fastapi import APIRouter, HTTPException, Depends

from chat.schemas import ChatRequest, ChatResponse
from chat.service import get_chat_response
from auth.dependencies import get_current_user
from auth.models import User

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Accept a user query and return an AI-generated answer 
    using Retrieval-Augmented Generation (RAG).
    
    Ties the session security securely to the user's backend-verified JWT role.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        # Retrieve context filtered by the secure database-authenticated user role
        response = await get_chat_response(request.query, current_user.role)
        return response
    except Exception as e:
        print(f"[chat/router] Error: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail="An error occurred while processing your request."
        )
