from fastapi import APIRouter
from .chatbot import router as chatbot_router
from .quiz import router as quiz_router
from .summarizer import router as summarizer_router
from .rag import router as rag_router

router = APIRouter()
router.include_router(chatbot_router, prefix="/chatbot", tags=["Chatbot"])
router.include_router(quiz_router, prefix="/quiz", tags=["Quiz"])
router.include_router(summarizer_router, prefix="/summarizer", tags=["Summarizer"])
router.include_router(rag_router, prefix="/rag", tags=["RAG"])
