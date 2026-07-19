import os
import logging
from google import genai
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("MODEL", "gemini-2.5-flash")


def summarize(text: str):
    logger.info(f"Starting summarization for text length: {len(text)}")
    logger.debug(f"Input text: {text[:200]}...")

    prompt = f"""
You are an expert note summarizer.

Summarize the following note.

Rules:
- Keep important points.
- Maximum 8 bullet points.
- Preserve technical terms.
- Do not invent facts.

Text:

{text}
"""

    try:
        logger.info(f"Using model: {MODEL}")
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )
        logger.info(f"Received response from Gemini")
        logger.debug(f"Response text: {response.text[:200]}...")
        return response.text
    except Exception as e:
        logger.error(f"Error during summarization: {str(e)}")
        raise
