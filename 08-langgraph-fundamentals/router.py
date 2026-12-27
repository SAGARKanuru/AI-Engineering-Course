# AI Engineering Course - Video 8: LangGraph Fundamentals
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from rag_setup import llm, retriever, format_docs
from typing import Literal
from pydantic import BaseModel

class Route(BaseModel):
    kind: Literal["faq", "smalltalk", "escalate"]

class State(TypedDict):
    question: str
    kind: str
    answer: str

router_llm = llm.with_structured_output(Route)

def classify(state: State) -> dict:
    route = router_llm.invoke(
        "Classify this employee message: faq (a policy question), "
        "smalltalk, or escalate (angry, urgent or legal).\n\n"
        f"Message: {state['question']}")
    return {"kind": route.kind}

def answer_faq(state: State) -> dict:
    docs = retriever.invoke(state["question"])  # retriever from video 6
    reply = llm.invoke(f"Answer from these passages, citing (page N):\n"
                       f"{format_docs(docs)}\n\nQuestion: {state['question']}")
    return {"answer": reply.content}

def smalltalk(state: State) -> dict:
    return {"answer": llm.invoke(state["question"]).content}

def escalate(state: State) -> dict:
    return {"answer": "I've passed this to the HR team. They'll contact you "
                      "within one working day."}

builder = StateGraph(State)
for name, fn in [("classify", classify), ("answer_faq", answer_faq),
                 ("smalltalk", smalltalk), ("escalate", escalate)]:
    builder.add_node(name, fn)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", lambda s: s["kind"],
    {"faq": "answer_faq", "smalltalk": "smalltalk", "escalate": "escalate"})
for name in ["answer_faq", "smalltalk", "escalate"]:
    builder.add_edge(name, END)
router = builder.compile()

for q in ["How many vacation days do I get?", "Hi, how are you?",
          "This is unacceptable, I want to talk to a lawyer!"]:
    result = router.invoke({"question": q})
    print(f'{result["kind"]:<10} {result["answer"][:60]}')

print(router.get_graph().draw_mermaid())
