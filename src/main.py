import uvicorn
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from llm import llm
from schema import ChatRequest, ChatResponse

app = FastAPI()

@app.post("/chat", response_model=ChatResponse)
def generate_response(req:ChatRequest):
    response = llm.invoke(req.message)
    return ChatResponse(session_id=req.session_id, reply=response)

@app.post("/chat/stream")
def stream_response(req:ChatRequest):
    return StreamingResponse(llm.stream(req.message), media_type="text/event-stream")


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


