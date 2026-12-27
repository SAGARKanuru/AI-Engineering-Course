# AI Engineering Course - Video 5: Advanced RAG
# pip install openai pypdf chromadb rank-bm25 pydantic ; set OPENAI_API_KEY, MODEL, EMBED_MODEL

from advanced_rag import chunks, vector_search, hybrid_search, rerank

TESTS = [
    ("How many vacation days do new employees get?", "Time off"),
    ("Which expense code is used for client dinners?", "Expense codes"),
    ("What is EXP-4471 for?", "Expense codes"),
    ("Can I work from home on Fridays?", "Remote work"),
    ("What should I do if my laptop is stolen?", "Equipment"),
    ("Who approves a $3,000 trip?", "Travel and expenses"),
]

def evaluate(search) -> tuple[float, float]:
    hits, rr = 0, 0.0
    for question, section in TESTS:
        ranked = [chunks[i] for i in search(question)]
        found = [n for n, t in enumerate(ranked) if t.startswith(section)]
        if found:
            hits += 1
            rr += 1 / (found[0] + 1)
    return hits / len(TESTS), rr / len(TESTS)

for name, search in [
        ("vector", lambda q: vector_search(q, k=4)),
        ("hybrid", hybrid_search),
        ("hybrid + rerank", lambda q: rerank(q, hybrid_search(q, k=10)))]:
    hit, mrr = evaluate(search)
    print(f"{name:<16} hit@4 {hit:.2f}   MRR {mrr:.2f}")
