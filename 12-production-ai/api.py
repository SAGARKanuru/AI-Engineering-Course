# Video 12: FastAPI server (run: ADMIN_KEY=... uvicorn api:app --port 8000)
import os, secrets
from fastapi import FastAPI, Header, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from langgraph.types import Command
from assistant import assistant

app = FastAPI(title="Acme Support API")

class ChatIn(BaseModel):
    session_id: str = Field(max_length=64)
    message: str = Field(min_length=1, max_length=2000)

class ChatOut(BaseModel):
    reply: str
    waiting_for_approval: bool = False

def run(payload, session_id: str) -> ChatOut:
    config = {"configurable": {"thread_id": session_id}}
    result = assistant.invoke(payload, config)
    if "__interrupt__" in result:
        return ChatOut(reply="A support agent is reviewing this. One moment, please.",
                       waiting_for_approval=True)
    return ChatOut(reply=result["messages"][-1].content)

@app.post("/chat")
def chat(body: ChatIn) -> ChatOut:
    return run({"messages": [("user", body.message)]}, body.session_id)

@app.post("/approve/{session_id}")
def approve(session_id: str, approved: bool, x_admin_key: str = Header()) -> ChatOut:
    if not secrets.compare_digest(x_admin_key, os.environ["ADMIN_KEY"]):
        raise HTTPException(status_code=403, detail="Not allowed")
    decision = ({"type": "approve"} if approved else
                {"type": "reject", "message": "A support agent declined."})
    return run(Command(resume={"decisions": [decision]}), session_id)

app.mount("/", StaticFiles(directory="static", html=True), name="ui")
