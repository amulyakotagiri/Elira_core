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
print("ELIRA PROVIDER FAILURE TEST")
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
# INITIALIZE MODEL HEALTH
# ============================================================

for model in model_registry.list_models():

    manager.fallback.register_model(
        model
    )


# ============================================================
# PUT OPENROUTER PROVIDER INTO COOLDOWN
# ============================================================

manager.provider_health.failure(
    "OpenRouter",
    cooldown=60
)

print()
print(
    "OpenRouter provider intentionally "
    "placed into cooldown."
)

print(
    "All OpenRouter models should now "
    "be skipped."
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
# SEND REQUEST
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


# ============================================================
# PROVIDER STATUS
# ============================================================

print()
print("========================================")
print("PROVIDER STATUS")
print("========================================")

for status in (
    manager.provider_health.list_status()
):

    print(
        status["provider"],
        "->",
        status["status"]
    )


print()
print("========================================")
print("TEST COMPLETE")
print("========================================")