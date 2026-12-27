# AI Engineering Course - Video 3: Embeddings & Vector Databases
# pip install openai numpy chromadb ; set OPENAI_API_KEY and EMBED_MODEL

import chromadb

from embeddings import embed
from faq_data import FAQ, CATEGORIES

db = chromadb.PersistentClient(path="faq_db")
faq = db.get_or_create_collection(
    name="faq", configuration={"hnsw": {"space": "cosine"}})

faq.upsert(
    ids=[f"faq-{i}" for i in range(len(FAQ))],
    documents=FAQ,
    embeddings=embed(FAQ),
    metadatas=[{"category": c} for c in CATEGORIES],
)

results = faq.query(
    query_embeddings=embed(["Can I get my money back?"]),
    n_results=3,
)
for doc, dist in zip(results["documents"][0], results["distances"][0]):
    print(f"{1 - dist:.2f}  {doc}")

# --- metadata filter ---
results = faq.query(
    query_embeddings=embed(["When will I be charged?"]),
    n_results=2,
    where={"category": "billing"},
)
for doc in results["documents"][0]:
    print(doc)

# --- hit rate @3 ---
TESTS = [
    ("Can I get my money back?", "faq-0"),
    ("I forgot my password", "faq-1"),
    ("How do I download my data?", "faq-3"),
    ("Are you open on weekends?", "faq-4"),
]

hits = 0
for question, expected_id in TESTS:
    res = faq.query(query_embeddings=embed([question]), n_results=3)
    hits += expected_id in res["ids"][0]

print(f"Hit rate @3: {hits}/{len(TESTS)}")
