import os
from groq import Groq
from providers.base_provider import BaseProvider


class GroqProvider(BaseProvider):
    """Fast cloud provider using Groq API."""

    def __init__(self, model: str = "openai/gpt-oss-120b"):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY is not set in environment.")
        self.client = Groq(api_key=api_key)
        self.model = model

    def generate(self, prompt: str, image_data=None) -> str:
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=2048,
        )
        return completion.choices[0].message.content or ""
