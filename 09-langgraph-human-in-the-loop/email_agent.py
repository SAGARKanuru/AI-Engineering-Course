# Video 9: email agent with human approval (interrupt + resume)
from setup import *
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

from langchain.tools import tool
from langgraph.types import interrupt

@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email to a colleague. A human must approve it first."""
    decision = interrupt({"to": to, "subject": subject, "body": body})
    if decision.get("approved"):
        # deliver(to, subject, body)   <- your real email code goes here
        return f"Email sent to {to}."
    return f"Not sent. Reviewer feedback: {decision.get('feedback', 'none')}"

def call_model(state: MessagesState) -> dict:
    return {"messages": [model.invoke(state["messages"])]}

tools = [search_handbook, send_email]
model = llm.bind_tools(tools)
builder = StateGraph(MessagesState)
builder.add_node("model", call_model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "model")
builder.add_conditional_edges("model", tools_condition)
builder.add_edge("tools", "model")
email_agent = builder.compile(checkpointer=InMemorySaver())

from langgraph.types import Command

config = {"configurable": {"thread_id": "email-1"}}
request = ("Email priya@acme.example a short summary of our "
           "remote work policy.")
result = email_agent.invoke({"messages": [("user", request)]}, config)

while "__interrupt__" in result:
    draft = result["__interrupt__"][0].value
    print(f"\nTO: {draft['to']}\nSUBJECT: {draft['subject']}\n{draft['body']}")
    answer = input("Send it? (y / or type feedback) ").strip()
    decision = ({"approved": True} if answer == "y"
                else {"approved": False, "feedback": answer})
    result = email_agent.invoke(Command(resume=decision), config)

print(result["messages"][-1].content)
