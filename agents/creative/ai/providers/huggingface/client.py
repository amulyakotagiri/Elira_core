import time
import requests

from ai.providers.huggingface.config import load_config


class HuggingFaceClient:
    """
    Low-level client for Hugging Face Inference Providers.
    """

    def __init__(self):

        self.config = load_config()

        self.base_url = self.config.base_url

        self.headers = {
            "Authorization":
                f"Bearer {self.config.api_key}",

            "Content-Type":
                "application/json"
        }

    def chat(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ):

        start_time = time.perf_counter()

        payload = {
            "model": model,

            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            "temperature": temperature,

            "max_tokens": max(
                max_tokens,
                256
            ),

            "stream": False
        }

        response = requests.post(
            f"{self.base_url}/v1/chat/completions",
            headers=self.headers,
            json=payload,
            timeout=120
        )

        latency = (
            time.perf_counter()
            - start_time
        )

        # =====================================================
        # HTTP ERROR
        # =====================================================

        if response.status_code >= 400:

            try:
                error_data = response.json()
            except Exception:
                error_data = response.text

            raise RuntimeError(
                f"Hugging Face HTTP "
                f"{response.status_code}: "
                f"{error_data}"
            )

        # =====================================================
        # JSON
        # =====================================================

        data = response.json()

        choices = data.get(
            "choices",
            []
        )

        if not choices:

            raise RuntimeError(
                "Hugging Face returned no choices."
            )

        choice = choices[0]

        message = choice.get(
            "message",
            {}
        )

        text = message.get(
            "content",
            ""
        )

        # =====================================================
        # EMPTY RESPONSE
        # =====================================================

        if not text:

            finish_reason = choice.get(
                "finish_reason"
            )

            reasoning = message.get(
                "reasoning",
                ""
            )

            if finish_reason == "length":

                raise RuntimeError(
                    "Hugging Face model reached "
                    "the output token limit before "
                    "producing final content."
                )

            if reasoning:

                raise RuntimeError(
                    "Hugging Face returned reasoning "
                    "but no final content."
                )

            raise RuntimeError(
                "Hugging Face returned no text."
            )

        # =====================================================
        # TOKEN USAGE
        # =====================================================

        usage = data.get(
            "usage",
            {}
        )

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
        # FINISH REASON
        # =====================================================

        finish_reason = choice.get(
            "finish_reason"
        )

        # =====================================================
        # RETURN
        # =====================================================

        return {
            "text": text.strip(),

            "model": data.get(
                "model",
                model
            ),

            "latency": latency,

            "prompt_tokens": prompt_tokens,

            "completion_tokens": completion_tokens,

            "total_tokens": total_tokens,

            "finish_reason": finish_reason
        }