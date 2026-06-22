from typing import Dict, List, Literal, Optional

from pydantic import BaseModel, Field


class RetrievalSource(BaseModel):
    page: Optional[int] = None
    score: float = Field(ge=-1.0, le=1.0)
    excerpt: str


class ActionPlan(BaseModel):
    action: str
    status: Literal["draft", "needs_input", "unsupported"]
    parameters: Dict[str, str]
    missing_fields: List[str]


class AssistantResponse(BaseModel):
    response_type: Literal["rag", "action", "conversation"]
    intent: str
    answer: str
    sources: List[RetrievalSource] = Field(default_factory=list)
    generation_mode: Literal["ollama", "extractive", "action", "conversation"]
    action: Optional[ActionPlan] = None
    warning: Optional[str] = None
