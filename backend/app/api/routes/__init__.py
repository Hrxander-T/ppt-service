from fastapi import APIRouter
from .extract import router as extract_router
from .export import router as export_router
from .summarize import router as summarize_router
from .insights import router as insights_router

router = APIRouter()
router.include_router(extract_router)
router.include_router(export_router)
router.include_router(summarize_router)
router.include_router(insights_router)