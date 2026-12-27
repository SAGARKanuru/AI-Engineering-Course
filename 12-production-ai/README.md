# Video 12: Production AI

The support assistant from video 11 (assistant.py, knowledge.py, tools.py, guardrails.py), plus:

- `api.py`: FastAPI server with `/chat`, and `/approve/{session_id}`, which needs the `x-admin-key` header
- `static/index.html`: a minimal chat page, served at http://localhost:8000
- `evals.py`: test questions with must / must-not phrases
- `tracing.py`: a callback that logs tokens, latency and cost for every model call
- `cache.py`: exact-match LLM caching

Tested with fastapi 0.168, langchain 1.7 and langgraph 1.3.

```
pip install fastapi uvicorn langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model" EMBED_MODEL="your-embedding-model"
export ADMIN_KEY="a-long-random-secret"
uvicorn api:app --port 8000          # then open http://localhost:8000
curl -s localhost:8000/chat -H 'Content-Type: application/json' -d @refund.json
curl -s -X POST 'localhost:8000/approve/s1?approved=true' -H "x-admin-key: $ADMIN_KEY"
python evals.py
python tracing.py                    # set PRICE_IN / PRICE_OUT to your model's prices
python cache.py
```

Before real customers: use a database checkpointer (e.g. PostgresSaver) instead of InMemorySaver, issue session IDs
server-side or behind login, add rate limiting, and keep ADMIN_KEY in a secret manager.
