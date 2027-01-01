from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Base interface for every language model provider."""

    @abstractmethod
    def generate(self, prompt: str, image_data=None) -> str:
        """Generate a response."""
        pass