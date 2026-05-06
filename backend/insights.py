import json
from ai import get_ai_provider

def extract_insights(slides: list) -> dict:
    ai = get_ai_provider()

    full_text = ""
    for slide in slides:
        if slide["texts"]:
            full_text += f"\nSlide {slide['slide']}:\n" + "\n".join(slide["texts"])

    if not full_text.strip():
        return {"insights": [], "stats": {}}

    prompt = f"""Analyze this PowerPoint and extract structured insights. Return ONLY this JSON, no extra text:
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
    return json.loads(raw)
