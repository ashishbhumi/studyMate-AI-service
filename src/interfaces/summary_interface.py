from pydantic import BaseModel
from typing import Optional


class SummaryRequest(BaseModel):
    content: str


class SummaryResponse(BaseModel):
    summary: str


class HealthResponse(BaseModel):
    status: str
    message: str
