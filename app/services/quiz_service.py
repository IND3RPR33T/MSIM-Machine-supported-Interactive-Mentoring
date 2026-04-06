from openai import AsyncOpenAI
import json
from app.core.config import settings
from app.core.prompts import QUIZ_GENERATION_PROMPT

class QuizService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def create_quiz(self, topic: str, num_questions: int, difficulty: str) -> list:
        prompt = QUIZ_GENERATION_PROMPT.format(topic=topic, num_questions=num_questions, difficulty=difficulty)
        
        response = await self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        
        data = json.loads(response.choices[0].message.content)
        return data.get("questions", data) # Standardize JSON output


quiz_service = QuizService()
