from openai import AsyncOpenAI
from app.core.config import settings
from app.core.prompts import SUMMARIZATION_PROMPT

class SummarizerService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def summarize_text(self, text: bytes) -> str:
        # Simple OpenAI integration
        text_content = text.decode("utf-8")
        prompt = SUMMARIZATION_PROMPT.format(text=text_content[:2000]) # Limit input
        
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content


summarizer_service = SummarizerService()
