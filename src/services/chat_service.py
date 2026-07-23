"""Chat service (placeholder)."""

import logging
from core.exceptions import ModelException


logger = logging.getLogger(__name__)


async def chat(message: str, context: str = None):
    """
    Chat with AI assistant.
    
    Args:
        message: User message
        context: Optional context for the conversation
    
    Returns:
        AI response
    """
    logger.info(f"Chat not yet implemented for message: {message[:50]}...")
    raise ModelException("Chat not yet implemented")
