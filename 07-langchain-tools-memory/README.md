# Video 7: LangChain Tools & Memory

Tested with langchain 1.7, langgraph 1.3, langchain-openai 1.8, langchain-chroma 1.2.

```
pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
export OPENAI_API_KEY="sk-..."
export MODEL="your-chat-model"
export EMBED_MODEL="your-embedding-model"
python tools.py          # define and inspect tools (safe calculator)
python tool_loop.py      # bind_tools + the tool loop by hand
python agent_memory.py   # create_agent + memory with a checkpointer
python assistant.py      # handbook assistant: search + calculator + memory
```

The calculator never uses eval(): it only allows numbers and + - * /.
