# Video 9: LangGraph Agents (human-in-the-loop)

Tested with langgraph 1.3 and langchain 1.7.

```
pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model" EMBED_MODEL="your-embedding-model"
python agent_graph.py   # model node + tools node + tools_condition
python watch.py         # stream every step (stream_mode="updates")
python email_agent.py   # drafts an email, pauses with interrupt(), resumes with Command(resume=...)
```

`send_email` does not send anything: the delivery line is a comment so you can plug in your own email service.
Type `y` to approve, or type feedback (e.g. "make it shorter") to get a revised draft.
