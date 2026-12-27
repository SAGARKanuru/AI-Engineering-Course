# AI Engineering Course - Video 3: Embeddings & Vector Databases
# pip install openai numpy chromadb ; set OPENAI_API_KEY and EMBED_MODEL

import os
from openai import OpenAI

client = OpenAI()
EMBED_MODEL = os.environ["EMBED_MODEL"]  # an embedding model name

def embed(texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [item.embedding for item in response.data]

vectors = embed(["How do I get a refund?", "Refund policy"])
print(len(vectors), "vectors of", len(vectors[0]), "numbers")
print(vectors[0][:4])
