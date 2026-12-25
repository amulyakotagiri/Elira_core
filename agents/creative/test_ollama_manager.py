from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.ollama.register import OllamaRegistrar
from ai.providers.ollama.provider import OllamaProvider

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest

from ai.capabilities.capability import Capability


print("=" * 60)
print("ELIRA AI MANAGER - OLLAMA QWEN3 TEST")
print("=" * 60)


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

OllamaRegistrar().register(
    model_registry
)

print()
print("Registered Ollama models:")

for model in model_registry.list_models():

    print(
        "-",
        model.name,
        "|",
        model.provider
    )


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()

provider_registry.register(
    OllamaProvider()
)

print()
print("Registered Ollama provider:")
print("- Ollama")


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
        "Return only the rewritten sentence: "
        "The corridor began to wind and twist, "
        "leading us deeper into the bowels of Aetheria."
    ),

    capability=Capability.LINE_EDITING,

    temperature=0.1,

    max_tokens=150,

    preferred_model="qwen3:8b",

    preferred_provider="Ollama"
)


# ============================================================
# SEND REQUEST
# ============================================================

print()
print("Sending request...")
print()


response = manager.generate(
    request
)


# ============================================================
# RESULT
# ============================================================

print("=" * 60)
print("RESULT")
print("=" * 60)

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
print("=" * 60)
print("OLLAMA AI MANAGER TEST COMPLETE")
print("=" * 60)