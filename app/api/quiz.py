from fastapi import APIRouter, HTTPException
from app.schemas.quiz_schema import QuizRequest, QuizResponse
from app.services.quiz_service import quiz_service

router = APIRouter()

@router.post("/generate", response_model=QuizResponse)
async def generate_quiz(request: QuizRequest):
    try:
        quiz = await quiz_service.create_quiz(request.topic, request.num_questions, request.difficulty)
        return QuizResponse(quiz=quiz)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
