import os

from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass
class OpenRouterConfig:
    """
    Configuration for OpenRouter.
    """

    api_key: str

    base_url: str

    app_name: str


def load_config() -> OpenRouterConfig:

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:

        raise ValueError(
            "OPENROUTER_API_KEY not found in .env"
        )

    return OpenRouterConfig(

        api_key=api_key,

        base_url=os.getenv(

            "OPENROUTER_BASE_URL",

            "https://openrouter.ai/api/v1"

        ),

        app_name=os.getenv(

            "APP_NAME",

            "ELIRA"

        )

    )