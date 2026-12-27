# AI Engineering Course - Video 8: LangGraph Fundamentals
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# No API key needed.

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    text: str
    word_count: int

def clean(state: State) -> dict:
    return {"text": state["text"].strip().lower()}

def count(state: State) -> dict:
    return {"word_count": len(state["text"].split())}

builder = StateGraph(State)
builder.add_node("clean", clean)
builder.add_node("count", count)
builder.add_edge(START, "clean")
builder.add_edge("clean", "count")
builder.add_edge("count", END)
graph = builder.compile()

print(graph.invoke({"text": "  Hello LangGraph World  "}))
