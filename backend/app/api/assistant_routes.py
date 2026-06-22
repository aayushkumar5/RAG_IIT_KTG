from fastapi import APIRouter, HTTPException

from app.assistant_service import process_message
from app.core.config import DEFAULT_MODEL_TYPE, DEFAULT_OLLAMA_MODEL
from app.schemas.assistant_request import AssistantQueryRequest
from app.schemas.assistant_response import AssistantResponse


router = APIRouter(prefix="/assistant", tags=["assistant"])


@router.post("/query", response_model=AssistantResponse)
def query_assistant(request: AssistantQueryRequest):
    try:
        return process_message(
            request.message,
            request.mode,
            request.model_type,
            request.model_name,
        )
    except (FileNotFoundError, ValueError) as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


@router.get("/config")
def get_config():
    return {
        "default_model_type": DEFAULT_MODEL_TYPE,
        "ollama_model": DEFAULT_OLLAMA_MODEL,
        "supported_modes": ["auto", "rag", "action"],
        "supported_actions": ["create_ticket", "schedule_meeting", "apply_leave"],
    }
