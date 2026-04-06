from fastapi import FastAPI
from app.api import chatbot, quiz, summarizer, rag
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="MSIM AI Service")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to MSIM AI Service"}

# Include endpoints
app.include_router(chatbot.router, prefix="/chatbot", tags=["Chatbot"])
app.include_router(quiz.router, prefix="/quiz", tags=["Quiz"])
app.include_router(summarizer.router, prefix="/summarizer", tags=["Summarizer"])
app.include_router(rag.router, prefix="/rag", tags=["RAG"])
