import time
import requests

from ai.providers.openrouter.config import load_config


class OpenRouterClient:
    """
    Low-level HTTP client for OpenRouter.
    Returns the raw OpenRouter response.
    Parsing is handled by OpenRouterParser.
    """

    def __init__(self):

        self.config = load_config()

        self.base_url = self.config.base_url

        self.headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "HTTP-Referer": "https://github.com/elira",
            "X-Title": self.config.app_name,
            "Content-Type": "application/json"
        }

    def get_models(self):

        response = requests.get(
            f"{self.base_url}/models",
            headers=self.headers,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    def chat(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ):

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
                f"OpenRouter connection failed: {error}"
            )

        # =====================================================
        # RATE LIMIT
        # =====================================================

        if response.status_code == 429:

            raise RuntimeError(
                "OpenRouter rate limit. "
                "Please wait and try again."
            )

        # =====================================================
        # OTHER HTTP ERRORS
        # =====================================================

        if response.status_code >= 400:

            try:
                error_data = response.json()
            except Exception:
                error_data = response.text

            raise RuntimeError(
                f"OpenRouter HTTP "
                f"{response.status_code}: "
                f"{error_data}"
            )

        # =====================================================
        # JSON RESPONSE
        # =====================================================

        try:

            data = response.json()

        except Exception as error:

            raise RuntimeError(
                f"OpenRouter returned invalid JSON: {error}"
            )

        return data