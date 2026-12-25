from chapter.chapter_manager import ChapterManager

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

from revision.revision_assistant import RevisionAssistant


print()
print("========================================")
print("ELIRA REVISION ASSISTANT TEST")
print("========================================")


# ============================================================
# CHAPTER
# ============================================================

chapters = ChapterManager()

chapter = chapters.get_chapter(5)

if chapter is None:

    print("Chapter 5 not found.")
    raise SystemExit


text = chapter.draft

print()
print("Chapter:", chapter.number)
print("Title:", chapter.title)
print("Words:", chapter.word_count)
print("Characters:", len(text))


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
# REVISION ASSISTANT
# ============================================================

assistant = RevisionAssistant(
    ai_manager
)


# ============================================================
# TEST
# ============================================================

print()
print("Sending passage to ELIRA...")
print()

sample = text[:3000]

result = assistant.improve_prose(
    sample
)


# ============================================================
# RESULT
# ============================================================

print()
print("========================================")
print("REVISED PASSAGE")
print("========================================")

print()
print(result)

print()
print("========================================")
print("TEST COMPLETE")
print("========================================")