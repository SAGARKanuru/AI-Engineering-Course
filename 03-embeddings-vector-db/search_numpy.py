# AI Engineering Course - Video 3: Embeddings & Vector Databases
# pip install openai numpy chromadb ; set OPENAI_API_KEY and EMBED_MODEL

import numpy as np
from embeddings import embed

FAQ = [
    "Refunds: you can get a full refund within 30 days of purchase.",
    "Passwords: reset yours from Settings > Security.",
    "Billing: invoices are emailed on the 1st of each month.",
    "Exports: download your data as CSV or JSON from Settings.",
    "Support hours: Monday to Friday, 9am to 6pm IST.",
]

doc_vectors = np.array(embed(FAQ))

def search(query: str, k: int = 3):
    q = np.array(embed([query])[0])
    scores = doc_vectors @ q / (
        np.linalg.norm(doc_vectors, axis=1) * np.linalg.norm(q))
    best = np.argsort(scores)[::-1][:k]
    return [(FAQ[i], float(scores[i])) for i in best]

for text, score in search("Can I get my money back?"):
    print(f"{score:.2f}  {text}")
