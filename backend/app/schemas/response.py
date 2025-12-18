"""
Response schemas for the API.
"""

from typing import List
from pydantic import BaseModel, Field


class AskResponse(BaseModel):
    answer: str = Field(
        ...,
        description="Generated answer based on retrieved documents"
    )
    sources: List[str] = Field(
        default_factory=list,
        description="List of document sources used to generate the answer"
    )