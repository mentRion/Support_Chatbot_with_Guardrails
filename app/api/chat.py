from fastapi import APIRouter, HTTPException
from time import perf_counter
from app.schemas.chat import ChatRequest
from app.services.rag_service import ask_question
from app.services.handoff import (
    list_handoffs, update_handoff_status, record_conversation, get_analytics
)

router = APIRouter()

@router.post("/chat")
def chat(payload: ChatRequest):
    started = perf_counter()
    try:
        result = ask_question(payload.question, payload.conversation_id)
        record_conversation(
            payload.conversation_id,
            result.get("status", "unknown"),
            (perf_counter() - started) * 1000
        )
        return result
    except Exception as exc:
        # Do not return provider credentials, stack traces, or internal details.
        raise HTTPException(
            status_code=503,
            detail="The support assistant is temporarily unavailable. Please try again or contact human support."
        ) from exc

@router.get("/admin/handoffs")
def get_handoffs(limit: int = 100):
    # Protect this endpoint with authentication/authorization before production use.
    return {"items": list_handoffs(limit)}

@router.patch("/admin/handoffs/{handoff_id}")
def set_handoff_status(handoff_id: str, status: str):
    try:
        updated = update_handoff_status(handoff_id, status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    if not updated:
        raise HTTPException(status_code=404, detail="Handoff not found")
    return {"handoff_id": handoff_id, "status": status}


@router.get("/admin/analytics")
def analytics():
    # Protect this endpoint with authentication/authorization before production use.
    return get_analytics()
