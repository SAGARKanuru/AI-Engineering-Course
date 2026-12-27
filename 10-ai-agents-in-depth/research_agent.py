# Video 10: the full research agent: plan -> research -> write -> check
from setup import *

from pydantic import BaseModel, Field

class Plan(BaseModel):
    steps: list[str] = Field(description="2 to 4 short research questions")

planner = llm.with_structured_output(Plan)

task = ("Write a short welcome guide for a new hire: "
        "time off, remote work, and expenses.")

from langchain.agents import create_agent

researcher = create_agent(
    llm, tools=[search_handbook],
    system_prompt="You research the Acme handbook. Reply with short notes. "
                  "End every note with its page, like (page 2).")

writer = create_agent(
    llm, tools=[],
    system_prompt="You write friendly guides from research notes. Use only "
                  "facts from the notes. End every sentence with its (page N).")

def ask(agent, text: str) -> str:
    result = agent.invoke({"messages": [("user", text)]})
    return result["messages"][-1].content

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

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Research(TypedDict, total=False):
    task: str
    steps: list[str]
    notes: list[str]
    draft: str
    problems: list[str]
    attempts: int

def plan(state):
    prompt = f"Break this task into research questions:\n{state['task']}"
    return {"steps": planner.invoke(prompt).steps}

def research(state):
    return {"notes": [ask(researcher, step) for step in state["steps"]]}

def write(state):
    prompt = f"Task: {state['task']}\n\nNotes:\n" + "\n".join(state["notes"])
    if state.get("problems"):
        prompt += "\n\nFix these problems:\n" + "\n".join(state["problems"])
    return {"draft": ask(writer, prompt), "attempts": state.get("attempts", 0) + 1}

def check(state):
    return {"problems": check_citations(state["draft"], "\n".join(state["notes"]))}

def route(state):
    if not state["problems"] or state["attempts"] >= 3:
        return "done"
    return "rewrite"

builder = StateGraph(Research)
for name, node in [("plan", plan), ("research", research),
                   ("write", write), ("check", check)]:
    builder.add_node(name, node)
builder.add_edge(START, "plan")
builder.add_edge("plan", "research")
builder.add_edge("research", "write")
builder.add_edge("write", "check")
builder.add_conditional_edges("check", route, {"done": END, "rewrite": "write"})
research_agent = builder.compile()

draft = ""
for step in research_agent.stream({"task": task}, stream_mode="updates"):
    for node, update in step.items():
        draft = update.get("draft", draft)
        shown = update["problems"] if node == "check" else list(update)
        print(f"{node:>8}: {shown}")

print("\n" + draft)
