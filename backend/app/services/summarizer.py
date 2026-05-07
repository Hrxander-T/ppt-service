import json
from app.providers import get_ai_provider
from app.models.response import SummaryResponse
from app.core.errors import AppError
from app.core.logging import setup_logger

logger = setup_logger(__name__)

def summarize_presentation(slides: list) -> SummaryResponse:
    ai = get_ai_provider()

    full_text = ""
    for slide in slides:
        if slide["texts"]:
            full_text += f"\nSlide {slide['slide']}:\n" + "\n".join(slide["texts"])

    if not full_text.strip():
        raise AppError(422, "No text content found in presentation")

    logger.info(f"Summarizing presentation with {len(slides)} slides")

    prompt = f"""Analyze this PowerPoint and return ONLY this JSON, no extra text:
{{
  "summary": "2-3 sentence summary",
  "topic": "main topic",
  "takeaways": ["takeaway 1", "takeaway 2", "takeaway 3"]
}}

Slides:
{full_text}"""

    raw = ai.complete(prompt).strip().strip("```json").strip("```").strip()
    return SummaryResponse(**json.loads(raw))