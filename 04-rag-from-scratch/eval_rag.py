# AI Engineering Course - Video 4: RAG from Scratch (Chat with Your PDFs)
# pip install openai pypdf chromadb ; set OPENAI_API_KEY, MODEL and EMBED_MODEL

from rag import index, chunk_pages, load_pdf, retrieve, answer

index(chunk_pages(load_pdf("acme_handbook.pdf")))

TESTS = [
    ("How many vacation days do new employees get?", 2),
    ("How often are laptops replaced?", 4),
    ("Who approves travel over $2,000?", 5),
]

found = 0
for question, page in TESTS:
    hits = retrieve(question)
    found += any(h["page"] == page for h in hits)
print(f"Retrieval hit rate: {found}/{len(TESTS)}")

text, _ = answer("What is the CEO's salary?")
print(text)  # should say it doesn't know
