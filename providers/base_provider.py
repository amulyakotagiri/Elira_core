from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Base interface for every language model provider."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a response."""
        pass