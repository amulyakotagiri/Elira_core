from ai.manager.ai_manager import AIManager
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

from poetry.poetry_assistant import PoetryAssistant


print()
print("========================================")
print("ELIRA POETRY ASSISTANT")
print("========================================")


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()

OpenRouterRegistrar().register(
    model_registry
)

GeminiRegistrar().register(
    model_registry
)

GroqRegistrar().register(
    model_registry
)

HuggingFaceRegistrar().register(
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

ai_manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# POETRY ASSISTANT
# ============================================================

poetry = PoetryAssistant(
    ai_manager
)


# ============================================================
# WRITE POEM
# ============================================================

print()
print("WRITING POEM...")
print()

poem = poetry.write_poem(
    idea=(
        "A person standing alone in a ruined castle "
        "remembering someone they lost."
    ),
    style="dark fantasy",
    mood="melancholic and haunting",
    form="free verse"
)

print(poem)


# ============================================================
# CRITIQUE
# ============================================================

print()
print()
print("========================================")
print("POETRY CRITIQUE")
print("========================================")

print()

critique = poetry.critique_poem(
    poem
)

print(critique)


# ============================================================
# TEST COMPLETE
# ============================================================

print()
print("========================================")
print("POETRY TEST COMPLETE")
print("========================================")