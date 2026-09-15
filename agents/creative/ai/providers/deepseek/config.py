import os

from dataclasses import dataclass
from dotenv import load_dotenv


load_dotenv()


@dataclass
class DeepSeekConfig:

    api_key: str

    base_url: str = "https://api.deepseek.com"


def load_config() -> DeepSeekConfig:

    api_key = os.getenv(
        "DEEPSEEK_API_KEY"
    )

    if not api_key:

        raise RuntimeError(
            "DEEPSEEK_API_KEY is not configured."
        )

    return DeepSeekConfig(
        api_key=api_key.strip()
    )