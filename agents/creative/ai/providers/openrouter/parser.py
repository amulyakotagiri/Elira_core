from ai.response import AIResponse


class OpenRouterParser:
    """
    Converts OpenRouter responses into AIResponse objects.
    """

    @staticmethod
    def parse(response: dict) -> AIResponse:

        choice = response["choices"][0]

        message = choice["message"]["content"]

        finish = choice.get("finish_reason")

        usage = response.get("usage", {})

        return AIResponse(

            success=True,

            content=message,

            model=response["model"],

            provider="OpenRouter",

            tokens_used=usage.get("total_tokens", 0),

            finish_reason=finish,

            error=None

        )