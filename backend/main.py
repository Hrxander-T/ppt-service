from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from dotenv import load_dotenv
from extractor import extract_ppt
from exporter import build_zip
from summarizer import summarize_presentation
from insights import extract_insights

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    return {"slides": slides}

@app.post("/export")
async def export(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    zip_bytes = build_zip(slides)
    return Response(
        content=zip_bytes,
        media_type="application/zip",
        headers={"Content-Disposition": "attachment; filename=extracted.zip"}
    )

@app.post("/summarize")
async def summarize(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    result = summarize_presentation(slides)
    return result


@app.post("/insights")
async def insights(file: UploadFile = File(...)):
    contents = await file.read()
    slides = extract_ppt(contents)
    result = extract_insights(slides)
    return result