"""Health check endpoint."""

from fastapi import APIRouter
from schemas.summary import HealthResponse


router = APIRouter()


@router.get("/health", response_model=HealthResponse, summary="Health Check", description="Check if the AI service is running and healthy")
async def health_check():
    """
    Health check endpoint to verify the service is running.
    """
    return HealthResponse(status="healthy", message="AI Service is running")
