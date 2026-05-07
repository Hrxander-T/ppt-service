from fastapi import APIRouter, UploadFile, File
from app.services.extractor import extract_ppt
from app.services.summarizer import summarize_presentation
from app.models.response import SummaryResponse

router = APIRouter()

@router.post("/summarize", response_model=SummaryResponse)
async def summarize(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    return summarize_presentation(slides)
