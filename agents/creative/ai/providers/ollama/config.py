import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class OllamaConfig:
    base_url: str
    default_model: str


def load_config() -> OllamaConfig:

    base_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    ).rstrip("/")

    default_model = os.getenv(
        "OLLAMA_DEFAULT_MODEL",
        "qwen3:8b"
    )

    return OllamaConfig(
        base_url=base_url,
        default_model=default_model
    )