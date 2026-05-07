from fastapi import APIRouter, UploadFile, File
from app.services.extractor import extract_ppt
from app.services.insights import extract_insights
from app.models.response import InsightsResponse

router = APIRouter()

@router.post("/insights", response_model=InsightsResponse)
async def insights(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    return extract_insights(slides)
