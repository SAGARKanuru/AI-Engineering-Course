# Video 11 capstone: the support assistant
import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import (HumanInTheLoopMiddleware,
                                         ModelCallLimitMiddleware)
from langgraph.checkpoint.memory import InMemorySaver
from knowledge import search_help
from tools import get_order, issue_refund, create_ticket
from guardrails import input_guard          # from video 10

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

SUPPORT_PROMPT = """You are the support assistant for Acme Cloud.
- Answer questions only from search_help, and cite pages like (page 3).
- Look up an order before you discuss or refund it.
- Follow the refund policy. Never promise a refund before it is issued.
- For outages, angry customers, or anything you can't solve: create_ticket.
- Be brief, friendly and honest. If you don't know, say so."""

assistant = create_agent(
    llm,
    tools=[search_help, get_order, issue_refund, create_ticket],
    system_prompt=SUPPORT_PROMPT,
    middleware=[input_guard,
                HumanInTheLoopMiddleware(interrupt_on={"issue_refund": True}),
                ModelCallLimitMiddleware(run_limit=8)],
    checkpointer=InMemorySaver(),
)
