import os
from .groq_provider import GroqProvider
# from .gemini_provider import GeminiProvider  # uncomment when needed

def get_ai_provider():
    provider = os.environ.get("AI_PROVIDER", "groq")
    if provider == "groq":
        return GroqProvider()
    # elif provider == "gemini":
    #     return GeminiProvider()
    raise ValueError(f"Unknown AI provider: {provider}")
