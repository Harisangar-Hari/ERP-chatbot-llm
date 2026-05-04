from fastapi import APIRouter
from app.graph.agent import run_agent
from app.schemas.chat import ChatRequest

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):
    message = request.message

    if not message:
        return {"response": "Message is required"}

    response = run_agent(message)
    return {"response": response}












# from fastapi import APIRouter
# from app.graph.agent import run_agent

# router = APIRouter()

# @router.post("/chat")
# def chat(payload: dict):
#     message = payload.get("message")
#     response = run_agent(message)
#     return {"response": response}