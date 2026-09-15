from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.groq.register import GroqRegistrar
from ai.providers.huggingface.register import HuggingFaceRegistrar
from ai.providers.ollama.register import OllamaRegistrar

from ai.providers.groq.provider import GroqProvider
from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.ollama.provider import OllamaProvider

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest

from ai.capabilities.capability import Capability


print("=" * 70)
print("ELIRA PROVIDER FALLBACK TEST")
print("=" * 70)


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

GroqRegistrar().register(model_registry)
HuggingFaceRegistrar().register(model_registry)
OllamaRegistrar().register(model_registry)


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()

provider_registry.register(GroqProvider())
provider_registry.register(HuggingFaceProvider())
provider_registry.register(OllamaProvider())


# ============================================================
# DISPLAY MODELS
# ============================================================

print()
print("REGISTERED MODELS")
print("-" * 70)

for model in model_registry.list_models():

    print(
        f"{model.provider} / "
        f"{model.name} | "
        f"priority={model.priority}"
    )


# ============================================================
# AI MANAGER
# ============================================================

manager = AIManager(
    model_registry=model_registry,
    provider_registry=provider_registry
)


# ============================================================
# REQUEST
# ============================================================

request = AIRequest(

    user_prompt=(
        "Rewrite this sentence in clear natural prose. "
        "Return ONLY the rewritten sentence. "
        "Do not provide reasoning or explanation.\n\n"
        "The corridor began to wind and twist, "
        "leading us deeper into the bowels of Aetheria."
    ),

    capability=Capability.LINE_EDITING,

    temperature=0.1,

    max_tokens=150
)


# ============================================================
# TEST
# ============================================================

print()
print("=" * 70)
print("STARTING FALLBACK TEST")
print("=" * 70)

print()
print(
    "NOTE: This test uses the real registered providers."
)
print(
    "The router will select the highest-priority healthy model."
)
print()


response = manager.generate(request)


# ============================================================
# RESULT
# ============================================================

print()
print("=" * 70)
print("FALLBACK TEST RESULT")
print("=" * 70)

print()
print("Success:", response.success)
print("Model:", response.model)
print("Provider:", response.provider)

print()
print("Generated text:")
print(response.content)

if response.error:

    print()
    print("Error:")
    print(response.error)


print()
print("=" * 70)
print("FALLBACK TEST COMPLETE")
print("=" * 70)