"""Flashcards generation endpoint."""

from fastapi import APIRouter, HTTPException
from schemas.flashcard import FlashcardRequest, FlashcardsResponse
from services.flashcard_service import generate_flashcards
from utils.validators import validate_content, validate_flashcard_count
from core.exceptions import ValidationException, AIServiceUnavailableException


router = APIRouter()


@router.post("/flashcards/generate", response_model=FlashcardsResponse, summary="Generate Flashcards", description="Generate AI-powered flashcards from note content")
async def generate_flashcards_endpoint(request: FlashcardRequest):
    """
    Generate flashcards for the given note content.
    """
    validate_content(request.note_content, "Note content")
    validate_flashcard_count(request.count)
    
    try:
        return generate_flashcards(request)
    except AIServiceUnavailableException as e:
        raise HTTPException(
            status_code=503,
            detail="Flashcard generation is temporarily unavailable. Please try again in a few moments."
        )
    except ValidationException as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate flashcards: {str(e)}")
