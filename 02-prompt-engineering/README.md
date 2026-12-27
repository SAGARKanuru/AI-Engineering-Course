# Video 2: Prompt Engineering in Code

```
pip install openai pydantic
export OPENAI_API_KEY="sk-..."
export MODEL="your-model-name"
python batch.py   # classify 3 tickets, write triage.csv
python eval.py    # accuracy on a small labeled test set
```

`classify()` uses JSON mode + Pydantic validation + retry (works with most providers).
`classify_strict()` uses native structured outputs (`chat.completions.parse`), where your model supports it.
