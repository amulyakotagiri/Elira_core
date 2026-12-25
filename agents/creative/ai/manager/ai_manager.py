from typing import Dict

from ai.manager.request import AIRequest
from ai.manager.router import AIRouter
from ai.manager.cache import ResponseCache
from ai.manager.fallback import FallbackManager
from ai.manager.provider_health_manager import ProviderHealthManager

from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry
from ai.inference.inference_engine import InferenceEngine

from ai.manager.health_monitor import ModelHealth
from ai.response import AIResponse


class AIManager:
    """
    Main AI entry point for ELIRA.

    Responsibilities:

    - Route requests to suitable models.
    - Rank models.
    - Check model health.
    - Check provider health.
    - Use response cache.
    - Execute inference.
    - Automatically fall back to another model/provider.
    """

    def __init__(
        self,
        model_registry: ModelRegistry,
        provider_registry: ProviderRegistry
    ):

        self.model_registry = model_registry

        self.provider_registry = provider_registry

        # Model-level health
        self.health: Dict[str, ModelHealth] = {}

        # Provider-level health
        self.provider_health = ProviderHealthManager()

        # Register every provider
        for model in model_registry.list_models():

            self.provider_health.register(
                model.provider
            )

        # Model router
        self.router = AIRouter(
            model_registry,
            self.health
        )

        # Response cache
        self.cache = ResponseCache()

        # Fallback manager
        self.fallback = FallbackManager(
            self.health,
            self.provider_health
        )

        # Inference engine
        self.inference = InferenceEngine(
            provider_registry
        )

    def generate(
        self,
        request: AIRequest
    ) -> AIResponse:

        models = self.router.models_for(
            request.capability
        )

        if not models:

            return AIResponse(
                success=False,
                content="",
                model="",
                provider="",
                error=(
                    "No healthy models available "
                    f"for capability: "
                    f"{request.capability}"
                )
            )

        # ---------------------------------------------------------
        # HONOR PREFERRED MODEL / PROVIDER
        # ---------------------------------------------------------

        preferred_model = getattr(
            request,
            "preferred_model",
            None
        )

        preferred_provider = getattr(
            request,
            "preferred_provider",
            None
        )

        if preferred_model or preferred_provider:

            preferred = []

            remaining = []

            for model in models:

                model_name = getattr(
                    model,
                    "name",
                    ""
                )

                model_provider = getattr(
                    model,
                    "provider",
                    ""
                )

                provider_name = str(
                    model_provider
                )

                matches_model = (
                    not preferred_model
                    or model_name == preferred_model
                )

                matches_provider = (
                    not preferred_provider
                    or provider_name.lower()
                    == preferred_provider.lower()
                )

                if matches_model and matches_provider:
                    preferred.append(model)

                else:
                    remaining.append(model)

            models = preferred + remaining

        if not preferred_provider and not preferred_model:
            models.sort(
                key=lambda m: 0 if "groq" in (getattr(m, "provider", "") or "").lower() else 1
            )

        print()

        print(
            f"AIManager found {len(models)} "
            f"available model(s)."
        )

        if preferred_model:

            print(
                "Preferred model:",
                preferred_model
            )

        if preferred_provider:

            print(
                "Preferred provider:",
                preferred_provider
            )

        def callback(model):

            key = self.cache.build_key(
                request,
                model.name
            )

            cached = self.cache.get(key)

            if cached:

                print(
                    f"✓ Cache hit: {model.name}"
                )

                return cached

            response = self.inference.generate(
                model=model,
                prompt=request.user_prompt,
                temperature=request.temperature,
                max_tokens=request.max_tokens
            )

            if response.success:

                self.cache.put(
                    key,
                    response
                )

            return response

        return self.fallback.execute(
            models,
            callback
        )
