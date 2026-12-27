# AI Engineering Course - Video 3: Embeddings & Vector Databases
# pip install openai numpy chromadb ; set OPENAI_API_KEY and EMBED_MODEL

from embeddings import embed
import numpy as np

def cosine(a, b) -> float:
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

q, refund, gpu = embed(["Can I get my money back?",
                        "Refund policy: full refund within 30 days.",
                        "GPU instances are billed per second."])
print(f"refund: {cosine(q, refund):.2f}")
print(f"gpu:    {cosine(q, gpu):.2f}")
