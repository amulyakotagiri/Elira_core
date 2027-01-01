import requests

from config.settings import OLLAMA_HOST


class OllamaProvider:

    def __init__(self, model="mistral"):
        self.model = model
        self.url = f"{OLLAMA_HOST}/api/generate"


    def generate(self, prompt, image_data=None):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            self.url,
            json=payload
        )

        response.raise_for_status()

        data = response.json()

        return data["response"]