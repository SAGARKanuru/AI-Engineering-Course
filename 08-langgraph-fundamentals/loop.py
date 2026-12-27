# AI Engineering Course - Video 8: LangGraph Fundamentals
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from rag_setup import llm, retriever, format_docs
import re

class State(TypedDict):
    question: str
    answer: str
    attempts: int

def write(state: State) -> dict:
    docs = retriever.invoke(state["question"])
    reply = llm.invoke(f"Answer from these passages, citing (page N):\n"
                       f"{format_docs(docs)}\n\nQuestion: {state['question']}")
    return {"answer": reply.content, "attempts": state["attempts"] + 1}

def check(state: State) -> str:
    cited = re.search(r"\(page \d+\)", state["answer"])
    if cited or state["attempts"] >= 3:
        return "done"
    return "retry"

builder = StateGraph(State)
builder.add_node("write", write)
builder.add_edge(START, "write")
builder.add_conditional_edges("write", check, {"retry": "write", "done": END})
cited_answer = builder.compile()

result = cited_answer.invoke(
    {"question": "How often are laptops replaced?", "attempts": 0})
print(result["attempts"], "attempt(s):", result["answer"])
