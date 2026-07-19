from typing import Dict, Any
import logging
from interfaces.summary_interface import SummaryRequest, SummaryResponse
from services.gemini_service import summarize

logger = logging.getLogger(__name__)


class AiService:
    def __init__(self):
        pass

    async def generate_summary(self, request: SummaryRequest) -> SummaryResponse:
        """
        Generate an AI summary for the given content using Gemini.
        """
        logger.info(f"Received summary request for content length: {len(request.content)}")
        logger.debug(f"Request content: {request.content[:200]}...")

        try:
            logger.info("Calling Gemini service for summarization")
            summary = summarize(request.content)
            logger.info(f"Successfully generated summary, length: {len(summary)}")
            logger.debug(f"Generated summary: {summary[:200]}...")
            return SummaryResponse(summary=summary)
            # return SummaryResponse(summary="This is a mock summary for testing purposes.")
        except Exception as e:
            logger.error(f"Failed to generate summary: {str(e)}")
            raise Exception(f"Failed to generate summary: {str(e)}")
