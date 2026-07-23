from pydantic import BaseModel, Field
from typing import List, Optional
from prompts.flashcard_prompt import DifficultyLevel


class FlashcardItem(BaseModel):
    question: str = Field(..., description="The flashcard question")
    answer: str = Field(..., description="The flashcard answer")


class FlashcardsResponse(BaseModel):
    flashcards: List[FlashcardItem] = Field(..., description="List of generated flashcards")


class FlashcardRequest(BaseModel):
    note_content: str = Field(..., description="The content of the note to generate flashcards from")
    count: int = Field(default=10, ge=5, le=20, description="Number of flashcards to generate (5-20)")
    difficulty: DifficultyLevel = Field(default=DifficultyLevel.MEDIUM, description="Difficulty level")
