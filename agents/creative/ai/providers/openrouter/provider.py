from ai.providers.provider import AIProvider

from ai.providers.openrouter.client import OpenRouterClient
from ai.providers.openrouter.parser import OpenRouterParser

from ai.response import AIResponse


class OpenRouterProvider(AIProvider):
    """
    OpenRouter implementation of AIProvider.
    """

    def __init__(self):

        super().__init__("OpenRouter")

        self.client = OpenRouterClient()

    def generate(

        self,

        model: str,

        prompt: str,

        temperature: float = 0.7,

        max_tokens: int = 2048,

    image_data=None) -> AIResponse:

        try:

            raw = self.client.chat(

                model=model,

                prompt=prompt,

                temperature=temperature,

                max_tokens=max_tokens

            )

            return OpenRouterParser.parse(raw)

        except Exception as e:

            return AIResponse(

                success=False,

                content="",

                model=model,

                provider="OpenRouter",

                error=str(e)

            )