from fastapi import APIRouter, UploadFile, File
from fastapi.responses import Response
from app.services.extractor import extract_ppt
from app.services.exporter import build_zip

router = APIRouter()

@router.post("/export")
async def export(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    zip_bytes = build_zip(slides)
    return Response(
        content=zip_bytes,
        media_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=extracted.zip"}
    )
