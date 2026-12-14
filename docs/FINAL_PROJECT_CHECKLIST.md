# GuardAI — Final Project Checklist

This checklist distinguishes code that is present from behavior that still needs a live integration test.

## Knowledge base and retrieval

- [x] FastAPI backend scaffold and health endpoint created.
- [x] 35 help-center articles collected in `data/help_articles/`.
- [x] Article metadata preserved in `metadata.json` (article ID, title, category, URL, update date, file path).
- [x] Markdown documents split by headings and chunk size.
- [x] 105 processed chunks are included in `data/processed_chunks.json`.
- [x] Local Sentence Transformers embedding service configured.
- [x] ChromaDB collection and indexing script configured.
- [x] Semantic retrieval implemented against the same ChromaDB path and collection used by indexing.
- [ ] Rebuild the local ChromaDB index on your machine using the commands in `README.md`.
- [x] Retrieval threshold is configurable.
- [ ] Tune the threshold using a labeled retrieval evaluation set.

## RAG and citations

- [x] Ollama LLM integration configured.
- [x] System instructions require answers to use retrieved help-center context.
- [x] Low-relevance retrieval triggers a handoff instead of an unsupported answer.
- [x] Sources are returned from retrieved article metadata, not invented by the model.
- [ ] Start Ollama, pull the configured model, and test end-to-end answer generation.
- [ ] Replace `help.example.com` demo URLs with real, authorized article URLs.
- [ ] Verify every published source URL and its article content.

## Guardrails

- [x] Pydantic request validation and input length limits implemented.
- [x] Starter pattern checks for selected prompt-injection and unsafe requests implemented.
- [x] System prompt tells the model to treat customer messages and retrieved text as untrusted data.
- [x] Output checks reject obvious credential-like strings, card-like digit sequences, and URLs not found in retrieved source metadata.
- [ ] Add and evaluate a robust semantic off-topic classifier.
- [ ] Add a stronger privacy/DLP layer and test false positives/false negatives.
- [ ] Perform adversarial prompt-injection testing. Keyword rules alone are not sufficient security.

## Human handoff and analytics

- [x] SQLite handoff records implemented.
- [x] Handoff reasons and statuses are stored.
- [x] Customer-requested human handoff is supported.
- [x] Admin endpoints for listing and updating handoffs implemented.
- [x] Chat request metrics and handoff-rate calculation implemented.
- [x] Streamlit admin dashboard implemented.
- [ ] Connect a real ticketing system, email notification, or human-agent queue.
- [ ] Add authentication and role-based authorization before exposing admin endpoints.

## Frontend and deployment

- [x] Streamlit customer chat frontend implemented.
- [x] Dockerfile and Docker Compose development configuration added.
- [ ] Run the frontend and backend together locally.
- [ ] Test Docker Compose startup, persistent volumes, and Ollama model availability.
- [ ] Add production HTTPS, secrets management, monitoring, backups, and access controls before deployment.

## Testing

- [x] 40 manual evaluation cases prepared in `tests/test_cases.json`.
- [x] Evaluation result template created in `tests/evaluation_results.csv`.
- [x] Automated unit tests added for input/output checks and SQLite handoff behavior.
- [x] 11 automated unit tests passed during this project update.
- [ ] Run all 40 manual evaluation cases and fill in actual behavior, result, and notes in `evaluation_results.csv`.
- [ ] Record prompt-injection findings and remediation.
- [ ] Run end-to-end tests with the actual embedding model, ChromaDB index, and Ollama model.

## Run order

From the project root:

```bash
# 1. Install dependencies and activate your virtual environment
pip install -r requirements.txt

# 2. Prepare and index the articles
python scripts/chunk_articles.py
python scripts/index_documents.py

# 3. Check retrieval
python scripts/check_vector_search.py

# 4. Start Ollama and download the model
ollama pull llama3.1:8b

# 5. Start the API
uvicorn app.main:app --reload

# 6. Start the customer chat UI (new terminal)
streamlit run frontend/streamlit_app.py

# 7. Start the admin dashboard (new terminal)
streamlit run frontend/admin_dashboard.py

# 8. Run automated tests
pytest -q
```

**Current verification boundary:** The source files compile, the metadata and processed chunk JSON files parse, and 11 unit tests pass. A live end-to-end LLM/RAG run and the 40 manual evaluation cases have not yet been completed. The included help-center URLs are demo placeholders.
