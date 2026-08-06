import requests

from ai.providers.openrouter.config import load_config


class OpenRouterClient:
    """
    Low-level HTTP client for OpenRouter.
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

        """
        Fetch every available model.
        """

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

        response = requests.post(

            f"{self.base_url}/chat/completions",

            headers=self.headers,

            json=payload,

            timeout=120

        )

        response.raise_for_status()

        return response.json()