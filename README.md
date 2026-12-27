# AI Engineering Course

Code for the **AI Engineering Course** on YouTube: 12 videos that take you from your first LLM API call to a
production-ready AI support assistant. Every folder holds the tested code for one video, with its own README.

| # | Video | What you build |
|---|-------|----------------|
| 1 | [LLM Fundamentals & Your First API Call](01-llm-fundamentals/) | Tokens, models, your first API call, a streaming chat loop |
| 2 | [Prompt Engineering in Code](02-prompt-engineering/) | Reliable prompts, valid JSON with Pydantic, batch classification, a tiny eval |
| 3 | [Embeddings & Vector Databases](03-embeddings-vector-db/) | Embeddings, cosine similarity, semantic search with Chroma |
| 4 | [RAG from Scratch](04-rag-from-scratch/) | Chat with your PDFs, with page citations |
| 5 | [Advanced RAG](05-advanced-rag/) | Hybrid search, re-ranking and query rewriting |
| 6 | [LangChain Fundamentals](06-langchain-fundamentals/) | Chains, structured output and RAG with LangChain |
| 7 | [LangChain Tools & Memory](07-langchain-tools-memory/) | Tools, the agent loop and memory with create_agent |
| 8 | [LangGraph Fundamentals](08-langgraph-fundamentals/) | State, nodes, edges, routing and loops |
| 9 | [LangGraph Agents: Human-in-the-Loop](09-langgraph-human-in-the-loop/) | interrupt() and Command(resume=...) for human approval |
| 10 | [AI Agents in Depth](10-ai-agents-in-depth/) | Planning, agent teams, guardrails and a research agent |
| 11 | [Capstone: Customer Support Assistant](11-capstone-support-assistant/) | RAG, tools, memory, approval and guardrails in one assistant |
| 12 | [Production AI](12-production-ai/) | FastAPI, chat UI, evals, tracing, caching and security |

## Setup

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."                        # never commit your key
export MODEL="your-chat-model" EMBED_MODEL="your-embedding-model"
```

Then open a video's folder and follow its README. Videos 1 to 5 use the OpenAI Python SDK directly; videos 6 to 12
use LangChain and LangGraph. The code works with any OpenAI-compatible API: set `OPENAI_BASE_URL` to use another provider.

## Notes

- Acme Cloud and its handbook / help center PDFs are fictional sample data made for this course.
- Tested with Python 3.12, openai 3.x, langchain 1.7, langgraph 1.3, chromadb 1.5 and fastapi 0.168.
- Model outputs vary from run to run, so your results may not match the videos word for word.
