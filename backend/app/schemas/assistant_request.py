from typing import Literal, Optional

from pydantic import BaseModel, Field


class AssistantQueryRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    mode: Literal["auto", "rag", "action"] = "auto"
    model_type: Literal["ollama", "extractive"] = "ollama"
    model_name: Optional[str] = Field(default=None, max_length=100)
