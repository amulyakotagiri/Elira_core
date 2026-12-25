import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class GroqConfig:
    api_key: str


def load_config() -> GroqConfig:

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found in .env"
        )

    return GroqConfig(
        api_key=api_key
    )