# AI Engineering Course - Video 7: LangChain Tools & Memory
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

from tools import calculator, get_today

llm_with_tools = llm.bind_tools([calculator, get_today])

msg = llm_with_tools.invoke("What is 18 times 22, plus 7?")
print(msg.content or "(no text)")
print(msg.tool_calls)

from langchain_core.messages import HumanMessage

TOOLS_BY_NAME = {t.name: t for t in [calculator, get_today]}

def run(question: str, max_steps: int = 5) -> str:
    messages = [HumanMessage(question)]
    for _ in range(max_steps):
        ai = llm_with_tools.invoke(messages)
        messages.append(ai)
        if not ai.tool_calls:
            return ai.content
        for call in ai.tool_calls:
            result = TOOLS_BY_NAME[call["name"]].invoke(call)
            print(f'  tool: {call["name"]}({call["args"]}) -> {result.content}')
            messages.append(result)
    return "Stopped: too many steps."

print(run("What is 18 times 22, plus 7?"))
