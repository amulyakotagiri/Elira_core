from ai.capabilities.capability import Capability

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest

from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.providers.provider import AIProvider
from ai.providers.registry import ProviderRegistry

from ai.response import AIResponse


# ============================================================
# MOCK PROVIDERS
# ============================================================

class FailingProvider(AIProvider):

    def __init__(self, name, error_message):

        super().__init__(name)

        self.error_message = error_message

    def generate(
        self,
        model,
        prompt,
        temperature=0.7,
        max_tokens=2048
    , image_data=None):

        print(
            f"   {self.name} intentionally failing..."
        )

        return AIResponse(
            success=False,
            content="",
            model=model,
            provider=self.name,
            error=self.error_message
        )


class SuccessfulProvider(AIProvider):

    def __init__(self, name):

        super().__init__(name)

    def generate(
        self,
        model,
        prompt,
        temperature=0.7,
        max_tokens=2048
    , image_data=None):

        print(
            f"   {self.name} generating response..."
        )

        return AIResponse(
            success=True,
            content=(
                "Fallback successful. "
                "The resilience system worked."
            ),
            model=model,
            provider=self.name,
            tokens_used=10,
            finish_reason="stop",
            error=None,
            metadata={}
        )


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()


# ============================================================
# MOCK MODELS
# ============================================================

model_registry.register(
    AIModel(
        name="Mock-Gemini",
        provider="Mock-Gemini",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=128000,
        max_output_tokens=4096,
        priority=10,
        enabled=True
    )
)


model_registry.register(
    AIModel(
        name="Mock-Groq",
        provider="Mock-Groq",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=128000,
        max_output_tokens=4096,
        priority=20,
        enabled=True
    )
)


model_registry.register(
    AIModel(
        name="Mock-OpenRouter",
        provider="Mock-OpenRouter",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=128000,
        max_output_tokens=4096,
        priority=30,
        enabled=True
    )
)


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()


provider_registry.register(
    FailingProvider(
        "Mock-Gemini",
        "Simulated Gemini rate limit"
    )
)


provider_registry.register(
    FailingProvider(
        "Mock-Groq",
        "Simulated Groq timeout"
    )
)


provider_registry.register(
    SuccessfulProvider(
        "Mock-OpenRouter"
    )
)


# ============================================================
# AI MANAGER
# ============================================================

manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# REQUEST
# ============================================================

request = AIRequest(
    user_prompt=(
        "Write one short creative paragraph."
    ),
    capability=Capability.CREATIVE_WRITING,
    temperature=0.7,
    max_tokens=200
)


# ============================================================
# RUN TEST
# ============================================================

print()
print("========================================")
print("ELIRA RESILIENCE TEST")
print("========================================")

response = manager.generate(
    request
)


# ============================================================
# RESULT
# ============================================================

print()
print("========================================")
print("FINAL RESULT")
print("========================================")

print(response)

print()
print("========================================")
print("TEST COMPLETE")
print("========================================")