"""Custom exceptions for the application."""


class AIException(Exception):
    """Base exception for AI-related errors."""

    def __init__(self, message: str, details: str = None):
        self.message = message
        self.details = details
        super().__init__(self.message)


class PromptException(AIException):
    """Exception raised when prompt generation or processing fails."""
    pass


class ValidationException(AIException):
    """Exception raised when input validation fails."""
    pass


class ModelException(AIException):
    """Exception raised when AI model interaction fails."""
    pass


class ParseException(AIException):
    """Exception raised when parsing AI response fails."""
    pass


class AIServiceUnavailableException(AIException):
    """Exception raised when AI service is temporarily unavailable (503)."""
    pass
