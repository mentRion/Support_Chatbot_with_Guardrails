"""Backward-compatible LLM entry point."""
from app.services.llm_service import generate_answer

__all__ = ["generate_answer"]
