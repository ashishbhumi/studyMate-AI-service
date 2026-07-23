import logging
from google import genai
from core.config import settings
from prompts.summary_prompt import build_summary_prompt

logger = logging.getLogger(__name__)

client = genai.Client(
    api_key=settings.gemini_api_key
)


def summarize(text: str):
    """Generate summary using Gemini AI."""
    logger.info(f"Starting summarization for text length: {len(text)}")
    logger.debug(f"Input text: {text[:200]}...")

    prompt = build_summary_prompt(text)

    try:
        logger.info(f"Using model: {settings.model}")
        response = client.models.generate_content(
            model=settings.model,
            contents=prompt,
        )
        logger.info(f"Received response from Gemini")
        logger.debug(f"Response text: {response.text[:200]}...")
        return response.text
    except Exception as e:
        logger.error(f"Error during summarization: {str(e)}")
        raise
