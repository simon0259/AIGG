
from fastapi import FastAPI, Request
from chatbot import graph
from schema import ChatRequest, ChatResponse

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    result = graph.invoke({"messages": request.messages})
    return ChatResponse(messages=result["messages"])

