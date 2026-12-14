from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "GuardAI"
    chroma_dir: str = str(ROOT_DIR / "data" / "chroma")
    collection_name: str = "help_articles"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    ollama_model: str = "llama3.1:8b"
    ollama_base_url: str = "http://localhost:11434"
    retrieval_top_k: int = 5
    max_distance: float = 0.75
    database_path: str = str(ROOT_DIR / "data" / "guardai.db")
    cors_origins: str = "http://localhost:8501"

settings = Settings()
