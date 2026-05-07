from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.errors import AppError, app_error_handler, generic_error_handler
from app.core.logging import setup_logger
from groq import APIStatusError
from app.core.errors import AppError, app_error_handler, groq_error_handler, generic_error_handler


logger = setup_logger(__name__)

app = FastAPI(title="PPT Analyzer", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(Exception, generic_error_handler)
app.add_exception_handler(APIStatusError, groq_error_handler)
app.add_exception_handler(Exception, generic_error_handler)
app.include_router(router)

@app.get("/")
def root():
    return {"status": "running", "version": "1.0.0"}



