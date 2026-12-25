from ai.response import AIResponse


class OpenRouterParser:
    """
    Converts OpenRouter responses into AIResponse objects.
    """

    @staticmethod
    def parse(response: dict) -> AIResponse:

        choice = response["choices"][0]

        message = choice.get(
            "message",
            {}
        )

        content = message.get(
            "content"
        )

        finish = choice.get(
            "finish_reason"
        )

        usage = response.get(
            "usage",
            {}
        )

        # Some models may return no final content.
        if content is None:
            content = ""

        success = bool(
            content.strip()
            if isinstance(content, str)
            else content
        )

        error = None

        if not success:

            if finish == "length":

                error = (
                    "Model reached the maximum output token "
                    "limit before producing final content."
                )

            else:

                error = (
                    "OpenRouter returned an empty response."
                )

        # =====================================================
        # TOKEN USAGE
        # =====================================================

        prompt_tokens = usage.get(
            "prompt_tokens",
            0
        ) or 0

        completion_tokens = usage.get(
            "completion_tokens",
            0
        ) or 0

        total_tokens = usage.get(
            "total_tokens",
            0
        ) or 0

        # =====================================================
        # AI RESPONSE
        # =====================================================

        return AIResponse(

            success=success,

            content=content,

            model=response.get(
                "model",
                ""
            ),

            provider="OpenRouter",

            tokens_used=total_tokens,

            prompt_tokens=prompt_tokens,

            completion_tokens=completion_tokens,

            finish_reason=finish,

            error=error,

            metadata={
                "usage": usage
            }
        )