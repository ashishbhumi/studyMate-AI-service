"""API v1 router that aggregates all endpoint routers."""

from fastapi import APIRouter
from api.v1.endpoints import health, summary, flashcards, quiz, chat


router = APIRouter()

# Include all endpoint routers
router.include_router(health.router, tags=["Health"])
router.include_router(summary.router, tags=["Summary"])
router.include_router(flashcards.router, tags=["Flashcards"])
router.include_router(quiz.router, tags=["Quiz"])
router.include_router(chat.router, tags=["Chat"])
