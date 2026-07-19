from fastapi import APIRouter, HTTPException
from interfaces.summary_interface import SummaryRequest, SummaryResponse, HealthResponse
from services.ai_service import AiService


router = APIRouter(prefix="/ai", tags=["AI"])
ai_service = AiService()


@router.get("/health", response_model=HealthResponse, summary="Health Check", description="Check if the AI service is running and healthy")
async def health_check():
    """
    Health check endpoint to verify the service is running.
    """
    return HealthResponse(status="healthy", message="AI Service is running")


@router.post("/summary", response_model=SummaryResponse, summary="Generate Summary", description="Generate an AI-powered summary for the given text content")
async def generate_summary(request: SummaryRequest):
    """
    Generate an AI summary for the given content.
    """
    if not request.content or len(request.content.strip()) == 0:
        raise HTTPException(status_code=400, detail="Content cannot be empty")
    
    return await ai_service.generate_summary(request)
