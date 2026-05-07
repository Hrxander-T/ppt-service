from app.core.config import settings
from .groq import GroqProvider
from .openai import OpenAIProvider
from .openrouter import OpenRouterProvider

def get_ai_provider():
    if settings.ai_provider == "groq":
        return GroqProvider()
    if settings.ai_provider == "openai":
        return OpenAIProvider()
    if settings.ai_provider == "openrouter":
        return OpenRouterProvider()
    raise ValueError(f"Unknown provider: {settings.ai_provider}")