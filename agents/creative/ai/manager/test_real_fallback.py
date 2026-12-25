from ai.capabilities.capability import Capability

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest

from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.openrouter.provider import OpenRouterProvider
from ai.providers.openrouter.register import OpenRouterRegistrar

from ai.providers.gemini.provider import GeminiProvider
from ai.providers.gemini.register import GeminiRegistrar

from ai.providers.groq.provider import GroqProvider
from ai.providers.groq.register import GroqRegistrar

from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.huggingface.register import HuggingFaceRegistrar


print()
print("========================================")
print("ELIRA FULL FALLBACK CHAIN TEST")
print("========================================")


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

openrouter_count = OpenRouterRegistrar().register(
    model_registry
)

gemini_count = GeminiRegistrar().register(
    model_registry
)

groq_count = GroqRegistrar().register(
    model_registry
)

huggingface_count = HuggingFaceRegistrar().register(
    model_registry
)


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()

provider_registry.register(
    OpenRouterProvider()
)

provider_registry.register(
    GeminiProvider()
)

provider_registry.register(
    GroqProvider()
)

provider_registry.register(
    HuggingFaceProvider()
)


# ============================================================
# AI MANAGER
# ============================================================

manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# INITIALIZE HEALTH FOR ALL MODELS
# ============================================================

for model in model_registry.list_models():

    manager.fallback.register_model(
        model
    )


# ============================================================
# PUT GEMINI INTO COOLDOWN
# ============================================================

for model in model_registry.list_models():

    if model.provider == "Gemini":

        health = manager.fallback.get_health(
            model
        )

        health.failure()

        print(
            f"Gemini cooldown: {model.name}"
        )


# ============================================================
# PUT GROQ INTO COOLDOWN
# ============================================================

for model in model_registry.list_models():

    if model.provider == "Groq":

        health = manager.fallback.get_health(
            model
        )

        health.failure()

        print(
            f"Groq cooldown: {model.name}"
        )


# ============================================================
# PUT HUGGING FACE INTO COOLDOWN
# ============================================================

for model in model_registry.list_models():

    if model.provider == "HuggingFace":

        health = manager.fallback.get_health(
            model
        )

        health.failure()

        print(
            f"Hugging Face cooldown: {model.name}"
        )


# ============================================================
# REQUEST
# ============================================================

request = AIRequest(

    user_prompt=(
        "Write exactly one short sentence "
        "about a dark fantasy castle."
    ),

    capability=Capability.CREATIVE_WRITING,

    temperature=0.7,

    max_tokens=100
)


# ============================================================
# RUN
# ============================================================

print()
print("========================================")
print("SENDING REQUEST")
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