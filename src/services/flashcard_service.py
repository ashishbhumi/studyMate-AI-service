import logging
from services.gemini_service import client
from core.config import settings
from prompts.flashcard_prompt import build_flashcard_prompt
from schemas.flashcard import FlashcardRequest, FlashcardsResponse
from utils.json_parser import parse_json_response
from utils.retry import retry
from core.exceptions import ParseException, AIServiceUnavailableException

logger = logging.getLogger(__name__)


@retry(max_attempts=3, delay=2.0, backoff=2.0)
def generate_flashcards(request: FlashcardRequest) -> FlashcardsResponse:
    """
    Generate flashcards from note content using Gemini AI.
    
    Args:
        request: FlashcardRequest containing note content, count, and difficulty
    
    Returns:
        FlashcardsResponse containing the generated flashcards
    """
    logger.info(f"Starting flashcard generation for content length: {len(request.note_content)}")
    logger.info(f"Count: {request.count}, Difficulty: {request.difficulty}")
    logger.debug(f"Input content: {request.note_content[:200]}...")

    try:
        # Build the prompt
        prompt = build_flashcard_prompt(
            request.note_content,
            request.count,
            request.difficulty
        )
        
        logger.info(f"Using model: {settings.model}")
        logger.debug(f"Prompt length: {len(prompt)}")
        
        # Call Gemini API
        response = client.models.generate_content(
            model=settings.model,
            contents=prompt,
        )
        
        logger.info("Received response from Gemini")
        logger.debug(f"Response text: {response.text[:200]}...")
        
        # Parse JSON response using utility
        parsed_data = parse_json_response(response.text, required_key="flashcards")
        
        flashcards = parsed_data["flashcards"]
        logger.info(f"Successfully generated {len(flashcards)} flashcards")
        
        return FlashcardsResponse(flashcards=flashcards)
            
    except ParseException as e:
        logger.error(f"Parse error during flashcard generation: {str(e)}")
        raise
    except Exception as e:
        error_str = str(e)
        logger.error(f"Error during flashcard generation: {error_str}")
        
        # Check for 503 service unavailable
        if "503" in error_str or "UNAVAILABLE" in error_str:
            raise AIServiceUnavailableException(
                "Flashcard generation is temporarily unavailable. Please try again in a few moments."
            )
        
        raise
