import json
from ai import get_ai_provider

def summarize_presentation(slides: list) -> dict:
    ai = get_ai_provider()

    full_text = ""
    for slide in slides:
        if slide["texts"]:
            full_text += f"\nSlide {slide['slide']}:\n" + "\n".join(slide["texts"])

    if not full_text.strip():
        return {"summary": "No text content found.", "topic": "", "takeaways": []}

    prompt = f"""Analyze this PowerPoint presentation and respond in this exact JSON format, no extra text:
{{
  "summary": "2-3 sentence overall summary",
  "topic": "main topic/purpose",
  "takeaways": ["takeaway 1", "takeaway 2", "takeaway 3"]
}}

Slides:
{full_text}"""

    raw = ai.complete(prompt).strip().strip("```json").strip("```").strip()
    return json.loads(raw)
