from fastapi import FastAPI
from controllers.ai_controller import router as ai_router
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="StudyMate AI Service",
    description="AI service for generating summaries and other AI-powered features",
    version="1.0.0"
)


# Include routers
app.include_router(ai_router)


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
