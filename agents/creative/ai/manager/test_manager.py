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


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()


# ============================================================
# REGISTER OPENROUTER
# ============================================================

openrouter_registrar = OpenRouterRegistrar()

openrouter_count = openrouter_registrar.register(
    model_registry
)

print()
print(
    f"Registered OpenRouter Free Models: "
    f"{openrouter_count}"
)


# ============================================================
# REGISTER GEMINI
# ============================================================

gemini_registrar = GeminiRegistrar()

gemini_count = gemini_registrar.register(
    model_registry
)

print(
    f"Registered Gemini Models: "
    f"{gemini_count}"
)


# ============================================================
# REGISTER GROQ
# ============================================================

groq_registrar = GroqRegistrar()

groq_count = groq_registrar.register(
    model_registry
)

print(
    f"Registered Groq Models: "
    f"{groq_count}"
)


# ============================================================
# REGISTER HUGGING FACE
# ============================================================

huggingface_registrar = HuggingFaceRegistrar()

huggingface_count = huggingface_registrar.register(
    model_registry
)

print(
    f"Registered Hugging Face Models: "
    f"{huggingface_count}"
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
# SHOW MODELS
# ============================================================

print()
print("========================================")
print("AVAILABLE MODELS")
print("========================================")

for model in model_registry.list_models():

    print(
        f"{model.name} -> {model.provider}"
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
        "Write one short dark fantasy "
        "paragraph about a mysterious castle."
    ),

    capability=Capability.CREATIVE_WRITING,

    temperature=0.8,

    max_tokens=500
)


# ============================================================
# FIRST REQUEST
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
print("RESPONSE")
print("========================================")

print(response)


# ============================================================
# CACHE TEST
# ============================================================

print()
print("========================================")
print("CALLING AGAIN - CACHE TEST")
print("========================================")

response = manager.generate(
    request
)

print(response)