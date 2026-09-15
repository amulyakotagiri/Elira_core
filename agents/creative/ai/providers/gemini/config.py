import os

from dataclasses import dataclass
from dotenv import load_dotenv


load_dotenv()


@dataclass
class GeminiConfig:
    """
    Configuration for Google Gemini.
    """

    api_key: str
    default_model: str


def load_config() -> GeminiConfig:

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found in .env"
        )

    return GeminiConfig(
        api_key=api_key,
        default_model=os.getenv(
            "GEMINI_DEFAULT_MODEL",
            "gemini-3.6-flash"
        )
    )