from abc import ABC, abstractmethod

class AIProvider(ABC):
    @abstractmethod
    def complete(self, prompt: str) -> str:
        """Send a prompt, get a text response back."""
        pass

