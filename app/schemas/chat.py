from pydantic import BaseModel, Field
from typing import Literal

class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    conversation_id: str | None = Field(default=None, max_length=100)

class Source(BaseModel):
    title: str
    url: str
    article_id: str | None = None

class ChatResponse(BaseModel):
    question: str
    answer: str
    status: Literal["answered", "needs_human", "blocked"]
    sources: list[Source] = Field(default_factory=list)
    handoff_id: str | None = None
