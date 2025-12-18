"""
Request schemas for the API.
"""

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="User question to be answered using RAG"
    )