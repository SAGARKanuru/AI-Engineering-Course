# Video 1: LLM Fundamentals & Your First API Call

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install openai
export OPENAI_API_KEY="sk-..."   # never commit your key
export MODEL="your-model-name"   # any chat model from your provider
```

| File | What it shows |
|---|---|
| first_call.py | First API call, reading the response, cost estimate |
| chat_basic.py | Chatbot with memory |
| chat_streaming.py | Chatbot with streaming replies |
| chat.py | Final version: streaming, retries, error handling, trimmed history |

Other OpenAI-compatible providers: also set `OPENAI_BASE_URL`.
