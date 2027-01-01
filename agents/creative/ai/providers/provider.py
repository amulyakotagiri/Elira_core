from abc import ABC, abstractmethod

from ai.response import AIResponse


class AIProvider(ABC):
    """
    Base class for every AI provider.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def generate(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        image_data=None) -> AIResponse:
        """
        Generate a response from the provider.
        """
        raise NotImplementedError