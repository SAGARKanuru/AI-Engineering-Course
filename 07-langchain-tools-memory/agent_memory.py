# AI Engineering Course - Video 7: LangChain Tools & Memory
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

from tools import calculator, get_today
from langchain.agents import create_agent

agent = create_agent(
    llm,
    tools=[calculator, get_today],
    system_prompt="You are a helpful study assistant. Use tools for math "
                  "and dates. Never guess a calculation.",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is 1250 / 8?"}]})
for m in result["messages"]:
    print(type(m).__name__, "|", m.content or m.tool_calls)

from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent(llm, tools=[calculator, get_today],
                     system_prompt="You are a helpful study assistant.",
                     checkpointer=InMemorySaver())

config = {"configurable": {"thread_id": "priya-1"}}

def chat(text: str) -> str:
    result = agent.invoke(
        {"messages": [{"role": "user", "content": text}]}, config)
    return result["messages"][-1].content

print(chat("Hi, I'm Priya. I study 45 minutes a day."))
print(chat("How many minutes is that in a 30-day month?"))
print(chat("What's my name?"))
