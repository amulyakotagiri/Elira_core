from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.huggingface.register import HuggingFaceRegistrar

from ai.providers.huggingface.provider import HuggingFaceProvider

from ai.manager.ai_manager import AIManager

from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


print("=" * 70)
print("ELIRA AI MANAGER - HUGGING FACE TEST")
print("=" * 70)


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

HuggingFaceRegistrar().register(
    model_registry
)


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()

provider_registry.register(
    HuggingFaceProvider()
)


# ============================================================
# SHOW REGISTERED MODEL
# ============================================================

print()
print("Registered Hugging Face model:")

for model in model_registry.list_models():

    print(
        f"- {model.name} | {model.provider}"
    )


# ============================================================
# AI MANAGER
# ============================================================

ai_manager = AIManager(
    model_registry=model_registry,
    provider_registry=provider_registry
)


# ============================================================
# REQUEST
# ============================================================

request = AIRequest(

    user_prompt=(
        "Rewrite this sentence in clear, natural prose. "
        "Return only the rewritten sentence:\n\n"
        "The corridor began to wind and twist, "
        "leading us deeper into the bowels of Aetheria."
    ),

    capability=Capability.LINE_EDITING,

    temperature=0.1,

    max_tokens=150,

    json_mode=False,

    preferred_model="openai/gpt-oss-120b:fastest",

    preferred_provider="HuggingFace"
)


# ============================================================
# GENERATE
# ============================================================

print()
print("Sending request...")

response = ai_manager.generate(
    request
)


# ============================================================
# RESULT
# ============================================================

print()
print("=" * 70)
print("RESULT")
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
print("HUGGING FACE AI MANAGER TEST COMPLETE")
print("=" * 70)