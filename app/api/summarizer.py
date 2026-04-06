from fastapi import APIRouter, HTTPException, UploadFile, File
from app.services.summarizer_service import summarizer_service

router = APIRouter()

@router.post("/summarize")
async def summarize(file: UploadFile = File(...)):
    try:
        content = await file.read()
        summary = await summarizer_service.summarize_text(content)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
