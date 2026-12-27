# Video 11 capstone: input guard (from video 10)
from langchain.agents.middleware import before_agent
from langchain.messages import AIMessage

BLOCKED = ["ignore previous instructions", "system prompt", "password is"]

@before_agent(can_jump_to=["end"])
def input_guard(state, runtime):
    text = state["messages"][-1].content.lower()
    if any(phrase in text for phrase in BLOCKED):
        return {"messages": [AIMessage("Sorry, I can't help with that.")],
                "jump_to": "end"}
    return None
