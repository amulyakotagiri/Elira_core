from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability
from ai.response import AIResponse

from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.groq.provider import GroqProvider
from ai.providers.groq.register import GroqRegistrar

from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.huggingface.register import HuggingFaceRegistrar

from ai.providers.ollama.provider import OllamaProvider
from ai.providers.ollama.register import OllamaRegistrar


# ============================================================
# FORCED FAILURE PROVIDERS
# ============================================================

class ForcedGroqFailureProvider(GroqProvider):

    def generate(
        self,
        model,
        prompt,
        temperature=0.7,
        max_tokens=2048
    , image_data=None):
        return AIResponse(
            success=False,
            content="",
            model=model,
            provider="Groq",
            tokens_used=0,
            prompt_tokens=0,
            completion_tokens=0,
            finish_reason=None,
            error="Forced test failure for Groq.",
            metadata={}
        )


class ForcedHuggingFaceFailureProvider(HuggingFaceProvider):

    def generate(
        self,
        model,
        prompt,
        temperature=0.7,
        max_tokens=2048
    , image_data=None):
        return AIResponse(
            success=False,
            content="",
            model=model,
            provider="HuggingFace",
            tokens_used=0,
            prompt_tokens=0,
            completion_tokens=0,
            finish_reason=None,
            error="Forced test failure for HuggingFace.",
            metadata={}
        )


# ============================================================
# HEADER
# ============================================================

print("=" * 70)
print("ELIRA PARAGRAPH PROVIDER 3-LEVEL FALLBACK TEST")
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

# Groq intentionally fails ONLY inside this test.
provider_registry.register(
    ForcedGroqFailureProvider()
)

# Hugging Face intentionally fails ONLY inside this test.
provider_registry.register(
    ForcedHuggingFaceFailureProvider()
)

# Real Ollama provider remains operational.
provider_registry.register(
    OllamaProvider()
)


# ============================================================
# DISPLAY
# ============================================================

print()
print("REGISTERED WRITING PROVIDERS")
print("-" * 70)

for model in model_registry.list_models():
    print(
        f"{model.provider} / {model.name} | "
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
# WRITING REQUEST
# ============================================================

request = AIRequest(
    user_prompt=(
        "Rewrite this sentence in clear natural fiction prose. "
        "Return ONLY the rewritten sentence. "
        "Do not provide reasoning or explanation.\n\n"
        "The corridor began to wind and twist, leading us "
        "deeper into the bowels of Aetheria."
    ),

    capability=Capability.LINE_EDITING,

    temperature=0.1,

    max_tokens=200,

    preferred_model="openai/gpt-oss-120b",

    preferred_provider="Groq"
)


# ============================================================
# RUN
# ============================================================

print()
print("=" * 70)
print("FORCING GROQ FAILURE")
print("=" * 70)

print()
print("FORCING HUGGING FACE FAILURE")
print("=" * 70)

print()
print("OLLAMA REMAINS OPERATIONAL")
print()


response = manager.generate(request)


# ============================================================
# RESULT
# ============================================================

print()
print("=" * 70)
print("RESULT")
print("=" * 70)

print()
print("Success:", response.success)
print("Final Model:", response.model)
print("Final Provider:", response.provider)

print()
print("Generated text:")
print(response.content)

if response.error:
    print()
    print("Error:")
    print(response.error)


# ============================================================
# VALIDATION
# ============================================================

print()
print("=" * 70)
print("FALLBACK VALIDATION")
print("=" * 70)

if (
    response.success
    and response.provider == "Ollama"
):

    print()
    print("PASSED")
    print()
    print("Groq failed.")
    print("Hugging Face failed.")
    print("Ollama successfully handled the writing request.")
    print()
    print("PARAGRAPH WRITING 3-LEVEL FALLBACK IS WORKING.")

else:

    print()
    print("FAILED")

    if response.success:
        print(
            "Fallback succeeded with:",
            response.provider
        )
    else:
        print("No fallback provider succeeded.")


print()
print("=" * 70)
print("PARAGRAPH FALLBACK TEST COMPLETE")
print("=" * 70)