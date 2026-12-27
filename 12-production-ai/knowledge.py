# Video 11 capstone: help center knowledge base + search_help tool
import os
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain.tools import tool

reader = PdfReader("acme_help_center.pdf")
pages = [Document(page.extract_text(), metadata={"page": i})
         for i, page in enumerate(reader.pages, 1)]
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(pages)

embeddings = OpenAIEmbeddings(model=os.environ["EMBED_MODEL"])
store = Chroma.from_documents(chunks, embeddings, collection_name="help")
retriever = store.as_retriever(search_kwargs={"k": 3})

@tool
def search_help(query: str) -> str:
    """Search the Acme Cloud help center: plans, billing, refunds,
    accounts, outages and data."""
    docs = retriever.invoke(query)
    return "\n\n".join(f"(page {d.metadata['page']}) {d.page_content}"
                       for d in docs)
