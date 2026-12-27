# AI Engineering Course - Video 7: LangChain Tools & Memory
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from tools import tool, calculator, get_today

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_pdf(path: str) -> list[Document]:
    reader = PdfReader(path)
    return [Document(page_content=page.extract_text() or "",
                     metadata={"source": path, "page": n})
            for n, page in enumerate(reader.pages, start=1)]

splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=80)
chunks = splitter.split_documents(load_pdf("acme_handbook_v2.pdf"))

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

embeddings = OpenAIEmbeddings(model=os.environ["EMBED_MODEL"])
store = Chroma.from_documents(chunks, embeddings,
                              collection_name="handbook",
                              persist_directory="lc_db")

retriever = store.as_retriever(search_kwargs={"k": 4})

@tool
def search_handbook(query: str) -> str:
    """Search the Acme Cloud employee handbook. Use it for any question
    about company policies. Returns passages with page numbers."""
    docs = retriever.invoke(query)
    return "\n\n".join(f"(page {d.metadata['page']}) {d.page_content}"
                       for d in docs)

assistant = create_agent(
    llm,
    tools=[search_handbook, calculator, get_today],
    system_prompt=("You help Acme Cloud employees. Use search_handbook for "
                   "policy questions and cite pages like (page 2). Use the "
                   "calculator for math. If the handbook doesn't say, say so."),
    checkpointer=InMemorySaver(),
)

config = {"configurable": {"thread_id": "employee-42"}}
while True:
    text = input("you> ").strip()
    if text in {"quit", "exit"}:
        break
    result = assistant.invoke(
        {"messages": [{"role": "user", "content": text}]}, config)
    print("bot>", result["messages"][-1].content)
