"""Summary generation service."""

import logging
from schemas.summary import SummaryRequest, SummaryResponse
from services.gemini_service import summarize
from core.exceptions import ModelException


logger = logging.getLogger(__name__)


async def generate_summary(request: SummaryRequest) -> SummaryResponse:
    """
    Generate an AI summary for the given content using Gemini.
    
    Args:
        request: SummaryRequest containing the content to summarize
    
    Returns:
        SummaryResponse containing the generated summary
    """
    logger.info(f"Received summary request for content length: {len(request.content)}")
    logger.debug(f"Request content: {request.content[:200]}...")

    try:
        logger.info("Calling Gemini service for summarization")
        summary = summarize(request.content)
        logger.info(f"Successfully generated summary, length: {len(summary)}")
        logger.debug(f"Generated summary: {summary[:200]}...")
        return SummaryResponse(summary=summary)
    except Exception as e:
        logger.error(f"Failed to generate summary: {str(e)}")
        raise ModelException(f"Failed to generate summary: {str(e)}")
