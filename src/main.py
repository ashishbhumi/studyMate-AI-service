from fastapi import FastAPI
from api.v1.router import router as api_v1_router
from core.config import settings
from core.logging import logger


app = FastAPI(
    title=settings.app_name,
    description="AI service for generating summaries, flashcards, and other AI-powered features",
    version=settings.app_version,
    debug=settings.debug
)


# Include API v1 router
app.include_router(api_v1_router, prefix="/api/v1")


@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {
        "message": "StudyMate AI Service",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.on_event("startup")
async def startup_event():
    logger.info("Starting StudyMate AI Service...")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down StudyMate AI Service...")


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting uvicorn server on host 0.0.0.0, port 8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
