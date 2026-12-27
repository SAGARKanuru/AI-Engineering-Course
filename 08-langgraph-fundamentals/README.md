# Video 8: LangGraph Fundamentals

Tested with langgraph 1.3 and langchain 1.7.

```
pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
python hello_graph.py    # state, nodes, edges (no API key needed)
python reducers.py       # reducers + streaming updates (no API key needed)
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model" EMBED_MODEL="your-embedding-model"
python router.py         # conditional routing: faq / smalltalk / escalate
python loop.py           # loop until the answer cites a page (max 3 attempts)
```
