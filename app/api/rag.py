from fastapi import APIRouter, HTTPException
from app.schemas.rag_schema import RAGRequest, RAGResponse
from app.services.rag_service import rag_service

router = APIRouter()

@router.post("/query", response_model=RAGResponse)
async def query_rag(request: RAGRequest):
    try:
        answer = await rag_service.answer_query(request.query, request.context_id)
        return RAGResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
