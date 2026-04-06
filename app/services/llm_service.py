from openai import AsyncOpenAI
from app.core.config import settings
from app.core.prompts import CHAT_SYSTEM_PROMPT

class ChatbotService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def generate_response(self, user_id: str, message: str) -> str:
        # OpenAI V1.0+ integration
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": CHAT_SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content


chatbot_service = ChatbotService()
