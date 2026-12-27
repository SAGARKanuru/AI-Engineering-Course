# Video 10: AI Agents in Depth

Tested with langchain 1.7 and langgraph 1.3.

```
pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
python citations.py        # output guardrail in plain Python (no API key needed)
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model" EMBED_MODEL="your-embedding-model"
python plan.py             # planning with structured output
python team.py             # researcher + writer agents
python guardrails.py       # input guard, PII redaction, model/tool call limits
python research_agent.py   # the full graph: plan -> research -> write -> check (max 3 drafts)
```

`research_agent.py` is self-contained: it repeats the planner, agents and citation checker from the other files.
