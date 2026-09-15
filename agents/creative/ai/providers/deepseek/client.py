import time
import requests

from ai.providers.deepseek.config import load_config


class DeepSeekClient:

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

            "max_tokens": max_tokens
        }

        try:

            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=120
            )

        except requests.RequestException as error:

            raise RuntimeError(
                f"DeepSeek connection failed: {error}"
            )

        latency = (
            time.perf_counter()
            - start_time
        )

        if response.status_code >= 400:

            try:
                error_data = response.json()
            except Exception:
                error_data = response.text

            raise RuntimeError(
                f"DeepSeek HTTP "
                f"{response.status_code}: "
                f"{error_data}"
            )

        try:

            data = response.json()

        except Exception as error:

            raise RuntimeError(
                f"DeepSeek returned invalid JSON: {error}"
            )

        choices = data.get(
            "choices",
            []
        )

        if not choices:

            raise RuntimeError(
                "DeepSeek returned no choices."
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

        if not text:

            raise RuntimeError(
                "DeepSeek returned no text."
            )

        usage = data.get(
            "usage",
            {}
        )

        prompt_tokens = (
            usage.get("prompt_tokens", 0)
            or 0
        )

        completion_tokens = (
            usage.get("completion_tokens", 0)
            or 0
        )

        total_tokens = (
            usage.get("total_tokens", 0)
            or 0
        )

        finish_reason = choice.get(
            "finish_reason"
        )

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