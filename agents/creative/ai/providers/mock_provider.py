from ai.providers.provider import AIProvider
from ai.response import AIResponse


class MockProvider(AIProvider):

    def __init__(self):
        super().__init__("Mock")

    def generate(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    image_data=None) -> AIResponse:

        return AIResponse(
            success=True,
            content=f"[Mock AI Response]\n\n{prompt}",
            model=model,
            provider=self.name,
            tokens_used=len(prompt.split())
        )