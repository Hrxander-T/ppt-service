import json
from app.providers import get_ai_provider
from app.models.response import InsightsResponse
from app.core.errors import AppError
from app.core.logging import setup_logger

logger = setup_logger(__name__)

def extract_insights(slides: list) -> InsightsResponse:
    ai = get_ai_provider()

    full_text = ""
    for slide in slides:
        if slide["texts"]:
            full_text += f"\nSlide {slide['slide']}:\n" + "\n".join(slide["texts"])

    if not full_text.strip():
        raise AppError(422, "No text content found in presentation")

    logger.info(f"Extracting insights from {len(slides)} slides")

    prompt = f"""Analyze this PowerPoint and return ONLY this JSON, no extra text:
{{
  "insights": [
    {{"type": "fact|stat|quote|recommendation|warning", "text": "...", "slide": 1}}
  ],
  "stats": {{
    "total_slides": 0,
    "slides_with_data": 0,
    "dominant_theme": "..."
  }}
}}

Slides:
{full_text}"""

    raw = ai.complete(prompt).strip().strip("```json").strip("```").strip()
    return InsightsResponse(**json.loads(raw))