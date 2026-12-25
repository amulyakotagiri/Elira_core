from ai.manager.ai_manager import AIManager

from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.groq.provider import GroqProvider
from ai.providers.groq.register import GroqRegistrar

from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


print()
print("=" * 60)
print("ELIRA AI MANAGER - GROQ GPT-OSS 120B TEST")
print("=" * 60)
print()

# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

GroqRegistrar().register(
    model_registry
)

print("Registered Groq model:")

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
    GroqProvider()
)

# ============================================================
# AI MANAGER
# ============================================================

ai_manager = AIManager(
    model_registry,
    provider_registry
)

# ============================================================
# REQUEST
# ============================================================

request = AIRequest(
    user_prompt=(
        "Rewrite this sentence in polished dark-fantasy prose. "
        "Preserve the meaning. Return only the revised sentence:\n\n"
        "The corridor began to wind and twist, leading us "
        "deeper into the bowels of Aetheria."
    ),
    capability=Capability.LINE_EDITING,
    temperature=0.1,
    max_tokens=150
)

# ============================================================
# GENERATE
# ============================================================

print()
print("Sending request...")
print()

response = ai_manager.generate(
    request
)

# ============================================================
# RESULT
# ============================================================

print()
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
    print("ERROR:")
    print(response.error)

print()
print("=" * 60)
print("TEST COMPLETE")
print("=" * 60)