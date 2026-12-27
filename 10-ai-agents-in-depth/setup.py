# AI Engineering Course - Video 10: AI Agents in Depth
# pip install langgraph langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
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
import ast
import operator
from datetime import date
from langchain.tools import tool

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.USub: operator.neg}

def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("only + - * / and numbers are allowed")

@tool
def calculator(expression: str) -> str:
    """Evaluate basic arithmetic, like '18 * 3 + 4'. Use it for any math."""
    try:
        return str(_eval(ast.parse(expression, mode="eval").body))
    except Exception as err:
        return f"Error: {err}"

@tool
def get_today() -> str:
    """Return today's date as YYYY-MM-DD."""
    return date.today().isoformat()
@tool
def search_handbook(query: str) -> str:
    """Search the Acme Cloud employee handbook. Use it for any question
    about company policies. Returns passages with page numbers."""
    docs = retriever.invoke(query)
    return "\n\n".join(f"(page {d.metadata['page']}) {d.page_content}"
                       for d in docs)
