"""Compatibility wrapper over the single canonical Chroma collection."""
from app.services.vector_store import vector_store

class VectorStore:
    def add_chunks(self, ids, documents, embeddings, metadatas):
        vector_store._collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def count(self):
        return vector_store._collection.count()

    def search(self, query_embedding, limit=5):
        return vector_store._collection.query(
            query_embeddings=[query_embedding],
            n_results=limit,
            include=["documents", "metadatas", "distances"]
        )
