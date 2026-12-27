# AI Engineering Course - Video 8: LangGraph Fundamentals
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# No API key needed.

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
import operator
from typing import Annotated

class State(TypedDict):
    text: str
    log: Annotated[list[str], operator.add]

def clean(state: State) -> dict:
    return {"text": state["text"].strip().lower(), "log": ["cleaned"]}

def count(state: State) -> dict:
    n = len(state["text"].split())
    return {"log": [f"counted {n} words"]}

builder = StateGraph(State)
builder.add_node("clean", clean)
builder.add_node("count", count)
builder.add_edge(START, "clean")
builder.add_edge("clean", "count")
builder.add_edge("count", END)
graph = builder.compile()

for update in graph.stream({"text": "  Hi there  ", "log": []},
                           stream_mode="updates"):
    print(update)
