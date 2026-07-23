"""Chat endpoint (placeholder)."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from utils.validators import validate_content


router = APIRouter()


class ChatRequest(BaseModel):
    message: str = Field(..., description="User message")
    context: Optional[str] = Field(None, description="Optional conversation context")


class ChatResponse(BaseModel):
    response: str = Field(..., description="AI response")


@router.post("/chat", response_model=ChatResponse, summary="Chat", description="AI chat interface")
async def chat(request: ChatRequest):
    """
    Chat with AI assistant.
    """
    validate_content(request.message, "Message")
    
    # TODO: Implement chat service
    raise HTTPException(status_code=501, detail="Chat not yet implemented")
