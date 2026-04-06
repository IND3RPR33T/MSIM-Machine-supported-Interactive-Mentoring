from pydantic import BaseModel

class RAGRequest(BaseModel):
    query: str
    context_id: str

class RAGResponse(BaseModel):
    answer: str
