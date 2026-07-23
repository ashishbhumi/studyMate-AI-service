"""Summary generation endpoint."""

from fastapi import APIRouter, HTTPException
from schemas.summary import SummaryRequest, SummaryResponse
from services.summary_service import generate_summary
from utils.validators import validate_content


router = APIRouter()


@router.post("/summary", response_model=SummaryResponse, summary="Generate Summary", description="Generate an AI-powered summary for the given text content")
async def generate_summary_endpoint(request: SummaryRequest):
    """
    Generate an AI summary for the given content.
    """
    validate_content(request.content, "Content")
    
    try:
        return await generate_summary(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate summary: {str(e)}")
