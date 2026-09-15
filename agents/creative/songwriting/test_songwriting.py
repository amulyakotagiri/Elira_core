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

from songwriting.songwriting_assistant import SongwritingAssistant


print()
print("========================================")
print("ELIRA AI SONGWRITING ASSISTANT")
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
# SONGWRITING ASSISTANT
# ============================================================

songwriter = SongwritingAssistant(
    ai_manager
)


# ============================================================
# WRITE SONG
# ============================================================

print()
print("WRITING SONG...")
print()

song = songwriter.write_song(
    concept=(
        "A person leaves their hometown after losing "
        "someone they loved and promises to return "
        "when they finally find peace."
    ),
    genre="dark alternative / cinematic",
    mood="melancholic, emotional, hopeful",
    theme="loss, departure, memory, hope",
    structure=(
        "Verse 1, Pre-Chorus, Chorus, "
        "Verse 2, Pre-Chorus, Chorus, "
        "Bridge, Final Chorus, Outro"
    )
)

print(song)


# ============================================================
# SONG CRITIQUE
# ============================================================

print()
print()
print("========================================")
print("SONG CRITIQUE")
print("========================================")

print()

critique = songwriter.critique_song(
    song
)

print(critique)


# ============================================================
# TEST COMPLETE
# ============================================================

print()
print("========================================")
print("SONGWRITING TEST COMPLETE")
print("========================================")