# Video 11 capstone: chat loop with support-agent approval
from langgraph.types import Command
from assistant import assistant

config = {"configurable": {"thread_id": "customer-maya"}}

def review(request) -> dict:
    decisions = []
    for action in request["action_requests"]:
        print(f"[APPROVAL NEEDED] {action['name']} {action['args']}")
        ok = input("Support agent, approve? (y/n) ").strip().lower() == "y"
        decisions.append({"type": "approve"} if ok else
                         {"type": "reject", "message": "A support agent declined."})
    return {"decisions": decisions}

while True:
    message = input("You: ").strip()
    if message.lower() in {"quit", "exit"}:
        break
    result = assistant.invoke({"messages": [("user", message)]}, config)
    while "__interrupt__" in result:
        decision = review(result["__interrupt__"][0].value)
        result = assistant.invoke(Command(resume=decision), config)
    print("Assistant:", result["messages"][-1].content)
