from fastapi import Request
from fastapi.responses import JSONResponse
from groq import APIStatusError
from app.core.logging import setup_logger

logger = setup_logger(__name__)

class AppError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail

async def app_error_handler(request: Request, exc: AppError):
    logger.error(f"{request.url.path} → {exc.detail}")
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

async def groq_error_handler(request: Request, exc: APIStatusError):
    if exc.status_code == 413:
        msg = "Presentation is too large for AI processing. Try a smaller file."
    elif exc.status_code == 429:
        msg = "AI rate limit hit. Wait a moment and try again."
    elif exc.status_code == 401:
        msg = "Invalid AI API key. Check your .env file."
    else:
        msg = f"AI provider error: {exc.message}"
    logger.error(f"{request.url.path} → Groq {exc.status_code}: {exc.message}")
    return JSONResponse(status_code=502, content={"error": msg})

async def generic_error_handler(request: Request, exc: Exception):
    logger.exception(f"Unhandled error on {request.url.path}")
    return JSONResponse(status_code=500, content={"error": "Something went wrong. Check server logs."})