# Video 5: Advanced RAG

```
pip install openai pypdf chromadb rank-bm25 pydantic
export OPENAI_API_KEY="sk-..."
export MODEL="your-chat-model"
export EMBED_MODEL="your-embedding-model"
python advanced_rag.py   # chat: rewrite -> hybrid search -> re-rank -> answer
python compare.py        # hit@4 and MRR: vector vs hybrid vs hybrid + rerank
```

`acme_handbook_v2.pdf` is a fictional sample handbook made for this course. Use your own PDF with `PDF=your.pdf`.
