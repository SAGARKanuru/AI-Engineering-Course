# AI Engineering Course - Video 6: LangChain Fundamentals
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai",
                      temperature=0)

reply = llm.invoke("Explain RAG in one sentence.")
print(reply.content)

for chunk in llm.stream("Name three uses of embeddings."):
    print(chunk.content, end="", flush=True)
print()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly tutor. Answer in {style}."),
    ("human", "{question}"),
])

chain = prompt | llm | StrOutputParser()

print(chain.invoke({"style": "one short sentence",
                    "question": "What is a vector database?"}))

from typing import Literal
from pydantic import BaseModel

class Ticket(BaseModel):
    category: Literal["billing", "technical", "account",
                      "feature_request", "other"]
    urgency: Literal["low", "medium", "high"]
    summary: str

classifier = llm.with_structured_output(Ticket)

ticket = classifier.invoke("Our production database is down!")
print(ticket.category, ticket.urgency, "-", ticket.summary)
