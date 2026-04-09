from fastapi import APIRouter, Depends, Query, Header
from pydantic import BaseModel


router =  APIRouter()

class ChatRequest(BaseModel):
    user_id: str
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    return {
        "message": "Hi from lambda!",
    }