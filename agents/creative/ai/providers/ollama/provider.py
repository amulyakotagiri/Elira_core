from ai.providers.provider import AIProvider

from ai.providers.ollama.client import OllamaClient

from ai.response import AIResponse


class OllamaProvider(AIProvider):
    """
    Ollama implementation of AIProvider.
    """

    def __init__(self):

        super().__init__("Ollama")

        self.client = OllamaClient()

    def generate(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    image_data=None) -> AIResponse:

        try:

            result = self.client.chat(
                model=model,
                prompt=prompt,
                temperature=temperature,
                max_tokens=max_tokens
            )

            return AIResponse(
                success=True,

                content=result["text"],

                model=result.get(
                    "model",
                    model
                ),

                provider="Ollama",

                tokens_used=result.get(
                    "total_tokens",
                    0
                ),

                prompt_tokens=result.get(
                    "prompt_tokens",
                    0
                ),

                completion_tokens=result.get(
                    "completion_tokens",
                    0
                ),

                finish_reason=result.get(
                    "finish_reason"
                ),

                error=None,

                metadata={
                    "latency": result["latency"]
                }
            )

        except Exception as error:

            return AIResponse(
                success=False,

                content="",

                model=model,

                provider="Ollama",

                tokens_used=0,

                prompt_tokens=0,

                completion_tokens=0,

                finish_reason=None,

                error=str(error),

                metadata={}
            )