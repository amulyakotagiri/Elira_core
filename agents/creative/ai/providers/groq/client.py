import time

from groq import Groq

from ai.providers.groq.config import load_config


class GroqClient:

    def __init__(self):

        self.config = load_config()

        self.client = Groq(
            api_key=self.config.api_key
        )

    def chat(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 1024,
    ):

        start = time.perf_counter()

        response = self.client.chat.completions.create(
            model=model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=temperature,

            # GPT-OSS uses completion-token limits.
            max_completion_tokens=max_tokens,

            # Keep reasoning controlled so the model
            # does not consume the whole completion budget
            # before producing the actual edited text.
            reasoning_effort="low",

            # We only want the final answer in message.content.
            include_reasoning=False
        )

        latency = (
            time.perf_counter() - start
        )

        text = ""

        if response.choices:

            message = response.choices[0].message

            if message.content:
                text = message.content

        if not text:

            raise RuntimeError(
                "Groq returned an empty response."
            )

        # =====================================================
        # TOKEN USAGE
        # =====================================================

        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0

        if response.usage:

            prompt_tokens = (
                getattr(
                    response.usage,
                    "prompt_tokens",
                    0
                )
                or 0
            )

            completion_tokens = (
                getattr(
                    response.usage,
                    "completion_tokens",
                    0
                )
                or 0
            )

            total_tokens = (
                getattr(
                    response.usage,
                    "total_tokens",
                    0
                )
                or 0
            )

        # =====================================================
        # FINISH REASON
        # =====================================================

        finish_reason = None

        if response.choices:

            finish_reason = (
                response.choices[0].finish_reason
            )

        return {
            "text": text.strip(),

            "latency": latency,

            "prompt_tokens": prompt_tokens,

            "completion_tokens": completion_tokens,

            "total_tokens": total_tokens,

            "finish_reason": finish_reason
        }