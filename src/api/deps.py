"""FastAPI dependencies."""

from typing import AsyncGenerator
from fastapi import Depends
from core.config import settings


async def get_settings() -> AsyncGenerator:
    """Get application settings."""
    yield settings
