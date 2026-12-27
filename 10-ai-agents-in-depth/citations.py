# Video 10: an output guardrail in plain Python (no API key needed)
import re

CITE = r"\(page (\d+)\)"

def check_citations(text: str, notes: str) -> list[str]:
    allowed = set(re.findall(CITE, notes))
    problems = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        pages = re.findall(CITE, sentence)
        if not pages:
            problems.append(f"no citation: {sentence[:40]}")
        for page in pages:
            if page not in allowed:
                problems.append(f"page {page} is not in the notes")
    return problems

notes = "18 vacation days (page 2). Remote up to 3 days (page 3)."
print(check_citations("You get 18 days off (page 2). Enjoy!", notes))
print(check_citations("You can work remotely 3 days (page 7).", notes))
print(check_citations("You get 18 days off (page 2).", notes))
