from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import traceback

from retriever import retrieve_assessments
from llm import generate_reply

app = FastAPI(debug=True)


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


@app.get("/")
def root():
    return {"message": "SHL AI Assistant Running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        latest = ""

        for msg in reversed(request.messages):
            if msg.role == "user":
                latest = msg.content
                break

        recommendations = retrieve_assessments(latest)

        reply = generate_reply(
            request.messages,
            recommendations
        )

        return {
            "reply": reply,
            "recommendations": recommendations,
            "end_of_conversation": False
        }

    except Exception:
        return {
            "error": traceback.format_exc()
        }