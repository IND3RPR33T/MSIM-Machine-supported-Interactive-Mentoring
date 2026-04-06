from app.core.config import settings
from app.core.prompts import RAG_PROMPT
from openai import AsyncOpenAI
from fastapi import HTTPException


class RAGService:
    def __init__(self):
        # Lazy-load retriever to avoid startup crash when FAISS index doesn't exist yet
        self._retriever = None
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    @property
    def retriever(self):
        if self._retriever is None:
            from app.rag.retriever import RAGRetriever
            self._retriever = RAGRetriever(settings.faiss_store_path)
        return self._retriever

    async def answer_query(self, query: str, context_id: str) -> str:
        # 1. Retrieve context
        context = await self.retriever.retrieve(query)

        # 2. Augment prompt
        prompt = RAG_PROMPT.format(context=context, question=query)

        # 3. Generate response
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content


rag_service = RAGService()
