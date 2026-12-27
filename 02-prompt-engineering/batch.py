# AI Engineering Course - Video 2: Prompt Engineering in Code
# pip install openai pydantic ; set OPENAI_API_KEY and MODEL

import csv

from classify import classify

tickets = [
    "I can't log in since I changed my password.",
    "Please add dark mode to the dashboard.",
    "Production database is down, we are losing orders!",
]

with open("triage.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ticket", "category", "urgency", "human", "summary"])
    for text in tickets:
        t = classify(text)
        w.writerow([text, t.category, t.urgency, t.needs_human, t.summary])
        print(t.urgency, t.category, "-", t.summary)
