from openai import OpenAI
from .base import AIProvider
from app.core.config import settings

class OpenAIProvider(AIProvider):
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.openai_api_key,
            )
        self.model = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"

    def complete(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
