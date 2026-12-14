from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings

embeddings = HuggingFaceEmbeddings(
    model_name=settings.embedding_model,
    encode_kwargs={"normalize_embeddings": True}
)

vector_store = Chroma(
    collection_name=settings.collection_name,
    embedding_function=embeddings,
    persist_directory=settings.chroma_dir,
    collection_metadata={"hnsw:space": "cosine"}
)

def get_retriever():
    return vector_store.as_retriever(
        search_kwargs={"k": settings.retrieval_top_k}
    )

def search_with_scores(question: str, k: int | None = None):
    return vector_store.similarity_search_with_score(
        question,
        k=k or settings.retrieval_top_k
    )

def get_collection_count() -> int:
    return vector_store._collection.count()
