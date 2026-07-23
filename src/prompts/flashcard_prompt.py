from enum import Enum


class DifficultyLevel(str, Enum):
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


def build_flashcard_prompt(note_content: str, count: int, difficulty: DifficultyLevel) -> str:
    """
    Build a strict prompt for generating flashcards from note content.
    
    Args:
        note_content: The content of the note
        count: Number of flashcards to generate
        difficulty: Difficulty level (EASY, MEDIUM, HARD)
    
    Returns:
        The formatted prompt string
    """
    difficulty_text = {
        DifficultyLevel.EASY: "easy/beginner",
        DifficultyLevel.MEDIUM: "intermediate",
        DifficultyLevel.HARD: "hard/advanced",
    }[difficulty]

    return f"""You are an expert teacher.

Read the notes below and generate educational flashcards.

Rules:
- Return ONLY valid JSON.
- No markdown.
- No explanation.
- Generate exactly {count} flashcards.
- Difficulty level: {difficulty_text}.
- Every flashcard must have:
    question
    answer

JSON Format:
{{
  "flashcards":[
    {{
      "question":"",
      "answer":""
    }}
  ]
}}

Notes:
{note_content}"""
