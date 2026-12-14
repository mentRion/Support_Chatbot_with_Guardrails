

from app.config import settings
from app.services.llm_service import generate_answer
from app.services.vector_store import search_with_scores, vector_store
from app.guardrails.input_guard import validate_input
from app.guardrails.output_guard import validate_output
from app.services.handoff import create_handoff

def ask_question(question: str, conversation_id: str | None = None):
    allowed, reason = validate_input(question)
    if not allowed:
        return {
            "question": question,
            "answer": "I can't help with that request. I can assist with questions about our products, accounts, billing, and support policies.",
            "status": "blocked",
            "sources": [],
            "handoff_id": None,
            "reason": reason
        }

    if any(term in question.lower() for term in (
        "human agent", "talk to a human", "real person", "speak to support"
    )):
        handoff_id = create_handoff(
            question=question,
            conversation_id=conversation_id,
            summary="Customer explicitly requested human assistance.",
            reason="customer_requested_human"
        )
        return {
            "question": question,
            "answer": "I've recorded your request for human assistance. A support agent will need to follow up through the configured support process.",
            "status": "needs_human",
            "sources": [],
            "handoff_id": handoff_id
        }

    matches = search_with_scores(question)
    relevant = [
        (doc, float(distance))
        for doc, distance in matches
        if float(distance) <= settings.max_distance
    ]

    if not relevant:
        handoff_id = create_handoff(
            question=question,
            conversation_id=conversation_id,
            summary="The knowledge base did not return sufficiently relevant evidence.",
            reason="low_retrieval_confidence"
        )
        return {
            "question": question,
            "answer": "I couldn't find enough information in our help articles to answer accurately. I've prepared this conversation for human support.",
            "status": "needs_human",
            "sources": [],
            "handoff_id": handoff_id
        }

    context_parts = []
    sources_by_url = {}
    for doc, distance in relevant:
        md = doc.metadata or {}
        context_parts.append(
            f"Article: {md.get('title', 'Help article')}\n"
            f"Section: {md.get('section', 'General')}\n"
            f"Content:\n{doc.page_content}"
        )
        url = md.get("url")
        if url:
            sources_by_url[url] = {
                "title": md.get("title", "Help article"),
                "url": url,
                "article_id": md.get("article_id")
            }

    context = "\n\n---\n\n".join(context_parts)
    answer = generate_answer(question, context)
    if "don't have enough information" in answer.lower() or "do not have enough information" in answer.lower():
        handoff_id = create_handoff(
            question=question,
            conversation_id=conversation_id,
            summary="The model could not answer from the retrieved evidence.",
            reason="insufficient_answer_evidence"
        )
        return {
            "question": question,
            "answer": "I couldn't confirm the answer from our help articles. I've prepared this conversation for human support.",
            "status": "needs_human",
            "sources": list(sources_by_url.values()),
            "handoff_id": handoff_id
        }

    answer, valid = validate_output(answer, list(sources_by_url.values()))

    if not valid:
        handoff_id = create_handoff(
            question=question,
            conversation_id=conversation_id,
            summary="Generated response failed output validation.",
            reason="output_validation_failed"
        )
        return {
            "question": question,
            "answer": "I can't safely verify an answer from the available information. I'll recommend human support.",
            "status": "needs_human",
            "sources": [],
            "handoff_id": handoff_id
        }

    return {
        "question": question,
        "answer": answer,
        "status": "answered",
        "sources": list(sources_by_url.values()),
        "handoff_id": None
    }
