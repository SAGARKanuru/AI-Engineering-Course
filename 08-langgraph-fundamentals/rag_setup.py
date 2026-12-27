# AI Engineering Course - Video 8: LangGraph Fundamentals
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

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

def format_docs(docs):
    return "\n\n".join(f"(page {d.metadata['page']}) {d.page_content}" for d in docs)
