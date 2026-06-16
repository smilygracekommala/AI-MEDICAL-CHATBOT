from fastapi import FastAPI
from pydantic import BaseModel

from chatbot import medical_chat

app = FastAPI()

class Query(BaseModel):
    question:str

@app.post("/chat")

def chat(data:Query):

    answer = medical_chat(data.question)

    return {
        "response":answer
    }
