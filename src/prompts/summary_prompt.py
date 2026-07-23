"""Summary prompt template."""


def build_summary_prompt(text: str) -> str:
    """
    Build a prompt for generating a summary.
    
    Args:
        text: The text to summarize
    
    Returns:
        The formatted prompt string
    """
    return f"""You are an expert note summarizer.

Summarize the following note.

Rules:
- Keep important points.
- Maximum 8 bullet points.
- Preserve technical terms.
- Do not invent facts.

Text:

{text}"""
