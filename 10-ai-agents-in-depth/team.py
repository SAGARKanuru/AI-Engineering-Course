# Video 10: a researcher agent and a writer agent
from setup import *
from plan import plan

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

notes = [ask(researcher, step) for step in plan.steps]
for note in notes:
    print("-", note)
