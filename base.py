from abc import ABC, abstractclassmethod

class AIPlatform(ABC):
    @abstractclassmethod
    def chat(self, prompt: str) -> str:
        """Sends a prompt to the AI and returns the response text."""
        pass



