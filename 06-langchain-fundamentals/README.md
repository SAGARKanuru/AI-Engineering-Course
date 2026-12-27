# Video 6: LangChain Fundamentals

Tested with langchain 1.7, langchain-core 1.9, langchain-openai 1.8, langchain-chroma 1.2, chromadb 1.5.

```
pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
export OPENAI_API_KEY="sk-..."
export MODEL="your-chat-model"
export EMBED_MODEL="your-embedding-model"
python langchain_basics.py   # chat model, streaming, chains, structured output
python langchain_rag.py      # documents, splitter, Chroma, RAG chain, batch + stream
```

Pin these versions in requirements.txt; LangChain APIs change between releases.
