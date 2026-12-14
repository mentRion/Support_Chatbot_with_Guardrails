from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.chat import router as chat_router
from app.database.connection import initialize_database

app = FastAPI(
    title="GuardAI",
    description="Customer support chatbot with RAG and security guardrails",
    version="1.0.0"
)

origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Content-Type", "Authorization"]
)

@app.on_event("startup")
def startup():
    initialize_database()

@app.get("/")
def root():
    return {"message": "GuardAI API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

app.include_router(chat_router, prefix="/api", tags=["chat"])
