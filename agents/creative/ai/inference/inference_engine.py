import time

from ai.models.model import AIModel
from ai.providers.registry import ProviderRegistry
from ai.response import AIResponse


class InferenceEngine:
    """
    Executes inference using a specific AI model.

    It does not choose models.
    Model selection is handled by AIManager.
    """

    def __init__(self, provider_registry: ProviderRegistry):
        self.provider_registry = provider_registry

    def generate(
        self,
        model: AIModel,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        image_data=None,
    ) -> AIResponse:

        provider = self.provider_registry.get(model.provider)

        if provider is None:
            return AIResponse(
                success=False,
                content="",
                model=model.name,
                provider=model.provider,
                error="Provider not found.",
            )

        start_time = time.perf_counter()

        # Only pass images on when there is one
        extra = {}
        if image_data is not None:
            extra["image_data"] = image_data

        response = provider.generate(
            model=model.name,
            prompt=prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            **extra,
        )

        response.metadata["latency"] = time.perf_counter() - start_time

        return response
