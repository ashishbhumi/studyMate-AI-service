"""Chat prompt template (placeholder)."""


def build_chat_prompt(message: str, context: str = None) -> str:
    """
    Build a prompt for chat interaction.
    
    Args:
        message: User message
        context: Optional context for the conversation
    
    Returns:
        The formatted prompt string
    """
    if context:
        return f"""You are a helpful AI assistant.

Context:
{context}

User message:
{message}

Provide a helpful response."""
    else:
        return f"""You are a helpful AI assistant.

User message:
{message}

Provide a helpful response."""
