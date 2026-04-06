from fastapi import APIRouter, HTTPException
from app.schemas.chatbot_schema import ChatRequest, ChatResponse
from app.services.llm_service import chatbot_service

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = await chatbot_service.generate_response(request.user_id, request.message)
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
