"""Validation utilities."""

import re
from core.exceptions import ValidationException
from core.constants import MIN_FLASHCARDS, MAX_FLASHCARDS


def validate_content(content: str, field_name: str = "content") -> None:
    """
    Validate that content is not empty.
    
    Args:
        content: The content to validate
        field_name: Name of the field for error messages
    
    Raises:
        ValidationException: If content is empty
    """
    if not content or len(content.strip()) == 0:
        raise ValidationException(f"{field_name} cannot be empty")


def validate_flashcard_count(count: int) -> None:
    """
    Validate flashcard count is within allowed range.
    
    Args:
        count: Number of flashcards
    
    Raises:
        ValidationException: If count is out of range
    """
    if count < MIN_FLASHCARDS or count > MAX_FLASHCARDS:
        raise ValidationException(
            f"Flashcard count must be between {MIN_FLASHCARDS} and {MAX_FLASHCARDS}"
        )


def validate_email(email: str) -> bool:
    """
    Validate email format.
    
    Args:
        email: Email address to validate
    
    Returns:
        True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_url(url: str) -> bool:
    """
    Validate URL format.
    
    Args:
        url: URL to validate
    
    Returns:
        True if valid, False otherwise
    """
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return re.match(pattern, url) is not None
