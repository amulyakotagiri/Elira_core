import os

from dataclasses import dataclass
from dotenv import load_dotenv


# Load variables from .env
load_dotenv()


@dataclass
class HuggingFaceConfig:

    api_key: str

    base_url: str = "https://router.huggingface.co"


def load_config() -> HuggingFaceConfig:

    api_key = os.getenv(
        "HUGGINGFACE_API_KEY"
    )

    if not api_key:

        raise RuntimeError(
            "HUGGINGFACE_API_KEY is not configured."
        )

    # Remove accidental spaces/newlines
    api_key = api_key.strip()

    return HuggingFaceConfig(
        api_key=api_key
    )