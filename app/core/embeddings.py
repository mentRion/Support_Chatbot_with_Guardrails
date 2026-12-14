from sentence_transformers import SentenceTransformer
from app.config import settings

class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer(settings.embedding_model)

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:
        vectors = self.model.encode(
            texts, convert_to_numpy=True,
            normalize_embeddings=True, show_progress_bar=False
        )
        return vectors.tolist()

    def generate_embedding(self, text: str) -> list[float]:
        return self.generate_embeddings([text])[0]
