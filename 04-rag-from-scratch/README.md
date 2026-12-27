# Video 4: RAG from Scratch

```
pip install openai pypdf chromadb
export OPENAI_API_KEY="sk-..."
export MODEL="your-chat-model"
export EMBED_MODEL="your-embedding-model"
python rag.py                 # index acme_handbook.pdf, then ask questions
python rag.py your_file.pdf   # use your own PDF
python eval_rag.py            # retrieval hit rate + "I don't know" check
```

`acme_handbook.pdf` is a fictional sample handbook made for this course.
