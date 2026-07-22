from providers.base_provider import BaseProvider


class MockProvider(BaseProvider):
    """Temporary provider used while testing ELIRA."""

    def generate(self, prompt: str) -> str:
        return f"[Mock Model]\n\nI received the task:\n{prompt}"