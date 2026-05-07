from fastapi import APIRouter, UploadFile, File
from app.services.extractor import extract_ppt
from app.models.response import ExtractResponse

router = APIRouter()

@router.post("/extract", response_model=ExtractResponse)
async def extract(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    return ExtractResponse(slides=slides)
