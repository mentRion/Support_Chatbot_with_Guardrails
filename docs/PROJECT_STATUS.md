# GuardAI Project Status

This status is based on inspection of the supplied project archive and the updated source tree.

## Knowledge base

- 35 Markdown help articles are present.
- `metadata.json` contains 35 article records.
- Article URLs use `help.example.com` and are demo placeholders, not verified public pages.
- `data/processed_chunks.json` contains 105 chunks.
- Chunking script now resolves the project root relative to its own file rather than relying on a developer-specific absolute Windows path.

## Implemented in this update

- One canonical ChromaDB configuration: `data/chroma`, collection `help_articles`.
- Shared local Hugging Face embedding model configuration.
- Re-indexing script that uses the same vector store as retrieval.
- Semantic retrieval with a configurable distance threshold.
- Ollama LLM service and grounded-answer system instructions.
- FastAPI chat endpoint.
- Basic input checks for selected prompt-injection and unsafe-request patterns.
- Output checks for obvious credential-like strings, card-like digit sequences, and model-generated URLs not present in retrieved metadata.
- SQLite handoff records and handoff status updates.
- Chat request metrics and a simple Streamlit admin dashboard.
- Streamlit customer chat UI.
- 40 manual evaluation cases across seven categories.
- Dockerfile and Docker Compose development configuration.

## Verification performed

- Python source files passed `compileall`.
- JSON metadata and processed-chunk files parsed successfully.
- 40 manual evaluation prompts were counted and included.
- 11 automated unit tests cover input/output checks and SQLite handoff behavior.

## Not yet verified end to end

- The LLM was not called during this verification; Ollama must be installed/running and the configured model pulled.
- The embedding model and Chroma index must be rebuilt in the canonical `data/chroma` directory.
- The 40 manual evaluation cases have not been run; `evaluation_results.csv` is provided with `NOT_RUN` status.
- The `help.example.com` URLs are placeholders and must be replaced with real authorized article URLs before claiming that source links are verified.
- Prompt-injection resistance has not been penetration-tested. The current pattern checks are only starter controls and can be bypassed.
- Output checks are not a full privacy/DLP system or proof that every claim is grounded.
- Handoff records are stored locally in SQLite; no human agent notification or ticketing integration is connected.
- Admin endpoints are not authenticated. Do not expose them publicly until authentication and authorization are added.
- Docker Compose is intended for local development/demo use, not hardened production deployment.

## Recommended next run sequence

From the project root:

```bash
python scripts/chunk_articles.py
python scripts/index_documents.py
python scripts/check_vector_search.py
uvicorn app.main:app --reload
```

In separate terminals:

```bash
streamlit run frontend/streamlit_app.py
streamlit run frontend/admin_dashboard.py
pytest -q tests/test_guardrails.py tests/test_handoff.py
```

For Ollama:

```bash
ollama pull llama3.1:8b
```
