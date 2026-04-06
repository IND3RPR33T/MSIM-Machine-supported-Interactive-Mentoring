from pydantic import BaseModel
from typing import List, Optional

class QuizRequest(BaseModel):
    topic: str
    num_questions: int
    difficulty: str = "medium"

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correct_answer: str

class Quiz(BaseModel):
    questions: List[QuizQuestion]

class QuizResponse(BaseModel):
    quiz: List[dict] # Simplified for direct JSON object from LLM
