from ai.manager.request import AIRequest
from ai.manager.router import AIRouter
from ai.manager.cache import ResponseCache
from ai.manager.fallback import FallbackManager

from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry
from ai.inference.inference_engine import InferenceEngine

from ai.response import AIResponse


class AIManager:
    """
    Main AI entry point for ELIRA.
    """

    def __init__(

        self,

        model_registry: ModelRegistry,

        provider_registry: ProviderRegistry

    ):

        self.model_registry = model_registry

        self.provider_registry = provider_registry

        self.router = AIRouter(

            model_registry

        )

        self.cache = ResponseCache()

        self.fallback = FallbackManager()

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

                error="No suitable models."

            )

        def callback(model):

            key = self.cache.build_key(

                request,

                model.name

            )

            cached = self.cache.get(key)

            if cached:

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