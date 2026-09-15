import time

from google import genai
from google.genai import types

from ai.providers.gemini.config import load_config


class GeminiClient:
    """
    Low-level client for Google Gemini.
    """

    def __init__(self):

        self.config = load_config()

        self.client = genai.Client(
            api_key=self.config.api_key
        )

    def chat(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ):

        start_time = time.perf_counter()

        response = self.client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
            )
        )

        latency = (
            time.perf_counter()
            - start_time
        )

        # =====================================================
        # EXTRACT TEXT
        # =====================================================

        text_parts = []

        if response.candidates:

            for candidate in response.candidates:

                if not candidate.content:
                    continue

                if not candidate.content.parts:
                    continue

                for part in candidate.content.parts:

                    text = getattr(
                        part,
                        "text",
                        None
                    )

                    if text:
                        text_parts.append(text)

        text = "".join(text_parts).strip()

        if not text:

            raise RuntimeError(
                "Gemini returned no text."
            )

        # =====================================================
        # TOKEN USAGE
        # =====================================================

        usage = getattr(
            response,
            "usage_metadata",
            None
        )

        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0

        if usage:

            prompt_tokens = getattr(
                usage,
                "prompt_token_count",
                0
            ) or 0

            completion_tokens = getattr(
                usage,
                "candidates_token_count",
                0
            ) or 0

            total_tokens = getattr(
                usage,
                "total_token_count",
                0
            ) or 0

        # =====================================================
        # FINISH REASON
        # =====================================================

        finish_reason = None

        if response.candidates:

            finish_reason = getattr(
                response.candidates[0],
                "finish_reason",
                None
            )

            if finish_reason is not None:

                finish_reason = str(
                    finish_reason
                )

        # =====================================================
        # RETURN
        # =====================================================

        return {
            "text": text,

            "model": model,

            "latency": latency,

            "prompt_tokens": prompt_tokens,

            "completion_tokens": completion_tokens,

            "total_tokens": total_tokens,

            "finish_reason": finish_reason
        }