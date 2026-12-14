"""Compatibility retrieval helpers backed by the canonical Chroma collection."""
from app.services.vector_store import search_with_scores

def search_knowledge_base(question: str, top_k: int = 5):
    matches = []
    for document, distance in search_with_scores(question, k=top_k):
        matches.append({
            "content": document.page_content,
            "metadata": document.metadata or {},
            "distance": float(distance)
        })
    return matches
