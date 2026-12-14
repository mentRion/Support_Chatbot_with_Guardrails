
from app.core.embeddings import EmbeddingService
from app.core.vector_store import VectorStore


def main():
    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    query = "How do I reset my password?"

    # Generate query embedding
    query_embedding = embedding_service.generate_embedding(query)

    # Search ChromaDB
    results = vector_store.search(
        query_embedding=query_embedding,
        limit=5
    )

    print("\nRelevant help articles:\n")

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]

        print(f"Result {i + 1}")
        print(f"Article: {metadata.get('title', 'Unknown')}")
        print(f"Section: {metadata.get('section', 'Unknown')}")
        print(f"Content: {document}")
        print("-" * 50)


if __name__ == "__main__":
    main()
