# Video 9: stream every step of the agent
from setup import *

from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

tools = [search_handbook, calculator]   # tools from video 7
model = llm.bind_tools(tools)

def call_model(state: MessagesState) -> dict:
    return {"messages": [model.invoke(state["messages"])]}

builder = StateGraph(MessagesState)
builder.add_node("model", call_model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "model")
builder.add_conditional_edges("model", tools_condition)
builder.add_edge("tools", "model")
agent = builder.compile(checkpointer=InMemorySaver())

question = "How many vacation days do I get over my first 3 years?"
config = {"configurable": {"thread_id": "demo-2"}}
for step in agent.stream({"messages": [("user", question)]}, config,
                         stream_mode="updates"):
    for node, update in step.items():
        msg = update["messages"][-1]
        if getattr(msg, "tool_calls", None):
            print(f"{node:>6}: call {msg.tool_calls[0]['name']}"
                  f"({msg.tool_calls[0]['args']})")
        else:
            text = msg.content.replace("\n", " ")
            print(f"{node:>6}: {text[:60]}")
