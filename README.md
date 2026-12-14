# GuardAI — Customer Support Chatbot with RAG and Security Guardrails

Answers support questions **only from help-center articles**, with source
citations, input/output guardrails (prompt-injection, privacy, harmful
requests), and automatic human handoff when evidence is insufficient.

## Architecture

```
app/
  main.py            FastAPI app factory + CORS + init_db
  config.py          pydantic-settings (env/.env)
  api/               chat.py (POST /chat, GET /health, /stats) · handoff.py (POST/GET /handoff)
  core/              embeddings.py · retrieval.py (Chroma) · llm.py · rag.py
  guardrails/        safety_classifier.py · input_guard.py · output_guard.py
  services/          knowledge_base.py · conversation.py · handoff.py
  schemas/           chat.py (requests) · response.py (citations, stats)
  database/          connection.py · models.py (Conversation/Message/Handoff)
data/help_articles/  help_center_chunks.jsonl (220 chunks from 40 Zendesk articles)
scripts/             index_documents.py   → builds chroma_db/
frontend/            streamlit_app.py
tests/               guardrails · injection · handoff · rag/API
```

Chat flow: **input guard → semantic retrieval (threshold) → LLM/extraction →
output guard (grounding, PII, citation checks) → answer + sources**, or a
**handoff record + summary** when evidence/guardrails fail.

## Quickstart

```bash
python -m venv venv
venv\Scripts\activate        # Windows; source venv/bin/activate on macOS/Linux
pip install -r requirements.txt

# 1) (optional) refresh knowledge base from Zendesk
python help_center_chunks.py          # writes help_center_chunks.jsonl
cp help_center_chunks.jsonl data/help_articles/

# 2) build the vector index (downloads all-MiniLM-L6-v2 on first run)
python scripts/index_documents.py

# 3) run API + frontend
uvicorn app.main:app --reload          # http://127.0.0.1:8000/docs
streamlit run frontend/streamlit_app.py
```

No API keys needed: default `LLM_PROVIDER=extractive` answers strictly from
retrieved chunks. For generative answers set in `.env`:
`LLM_PROVIDER=openai` + `OPENAI_API_KEY=...` (or `anthropic`), then
`pip install openai` (or `anthropic`).

## API

| Endpoint | Description |
|---|---|
| `POST /chat` | `{message, conversation_id?, user_id?, history?}` → answer, `sources[]`, `handed_off`, `guardrail_blocked`, `latency_ms` |
| `POST /handoff` | Manual escalation with summary |
| `GET /handoff?status=open` | Open handoffs |
| `GET /health` | provider, KB chunk count, totals |
| `GET /stats` | conversations, handoffs, guardrail blocks, latency, reasons (dashboard metrics) |

## Tests

```bash
python -m pytest tests/ -q
```

Covers 40+ cases: normal/grounded answers, missing-info → handoff,
off-topic/arbitrary questions, all five spec injection attacks, privacy/PII,
harmful + bypass attempts. Retrieval test skips until the index is built.

## Security notes

- Guardrails are deterministic code (regex/classifier), not prompt-only checks.
- Retrieved articles and user messages are treated as untrusted input.
- Output must be grounded in retrieved chunks and may only cite retrieved URLs.
- PII patterns are blocked on output; secrets live in `.env` (git-ignored).
