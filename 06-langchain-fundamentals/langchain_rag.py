# AI Engineering Course - Video 6: LangChain Fundamentals
# pip install langchain langchain-openai langchain-chroma langchain-text-splitters pypdf
# set OPENAI_API_KEY, MODEL and EMBED_MODEL

import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai",
                      temperature=0)
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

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

print(len(chunks), "chunks")
print(chunks[1].metadata, chunks[1].page_content[:60])

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

embeddings = OpenAIEmbeddings(model=os.environ["EMBED_MODEL"])
store = Chroma.from_documents(chunks, embeddings,
                              collection_name="handbook",
                              persist_directory="lc_db")

retriever = store.as_retriever(search_kwargs={"k": 4})

for doc in retriever.invoke("How many vacation days do I get?"):
    print(doc.metadata["page"], doc.page_content[:50])

from langchain_core.runnables import RunnableParallel, RunnablePassthrough

def format_docs(docs: list[Document]) -> str:
    return "\n\n".join(f"[{i}] (page {d.metadata['page']}) {d.page_content}"
                       for i, d in enumerate(docs, start=1))

rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer using ONLY the numbered sources. Cite them like [1]. "
               "If they don't contain the answer, say you don't know."),
    ("human", "<sources>\n{context}\n</sources>\n\nQuestion: {question}"),
])

answer_chain = (RunnablePassthrough.assign(context=lambda x: format_docs(x["docs"]))
                | rag_prompt | llm | StrOutputParser())

rag = RunnableParallel(docs=retriever, question=RunnablePassthrough()) \
    .assign(answer=answer_chain)

result = rag.invoke("How many vacation days do new employees get?")
print(result["answer"])
print("pages:", [d.metadata["page"] for d in result["docs"]])

questions = ["How often are laptops replaced?",
             "Which expense code is for taxis?",
             "Can I work remotely on Fridays?"]

for result in rag.batch(questions):
    print("-", result["answer"])

for chunk in rag.stream("What is the learning budget?"):
    if "answer" in chunk:
        print(chunk["answer"], end="", flush=True)
print()
