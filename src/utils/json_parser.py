"""JSON parsing utilities."""

import json
import logging
from core.exceptions import ParseException


logger = logging.getLogger(__name__)


def clean_json_response(response_text: str) -> str:
    """
    Clean AI response text to extract valid JSON.
    
    Removes markdown code blocks and extra whitespace.
    
    Args:
        response_text: Raw response text from AI
    
    Returns:
        Cleaned JSON string
    """
    response_text = response_text.strip()
    
    # Remove markdown code blocks
    if response_text.startswith("```json"):
        response_text = response_text[7:]
    if response_text.startswith("```"):
        response_text = response_text[3:]
    if response_text.endswith("```"):
        response_text = response_text[:-3]
    
    return response_text.strip()


def parse_json_response(response_text: str, required_key: str = None) -> dict:
    """
    Parse JSON response from AI with error handling.
    
    Args:
        response_text: Raw response text from AI
        required_key: Optional key that must be present in the parsed JSON
    
    Returns:
        Parsed JSON as dictionary
    
    Raises:
        ParseException: If JSON parsing fails or required key is missing
    """
    try:
        cleaned_text = clean_json_response(response_text)
        parsed_data = json.loads(cleaned_text)
        
        if required_key and required_key not in parsed_data:
            logger.error(f"Response missing required key: {required_key}")
            raise ParseException(f"Invalid response format: missing '{required_key}' key")
        
        return parsed_data
        
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON: {str(e)}")
        logger.error(f"Response text: {response_text[:500]}...")
        raise ParseException("AI response is not valid JSON")
    except Exception as e:
        logger.error(f"Error parsing response: {str(e)}")
        raise ParseException(f"Failed to parse response: {str(e)}")
