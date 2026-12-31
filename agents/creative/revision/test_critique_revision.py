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

from writing.writing_critic import WritingCritic

from revision.revision_assistant import RevisionAssistant
from revision.revision_exporter import RevisionExporter


print()
print("========================================")
print("ELIRA CRITIQUE â†’ REVISION")
print("========================================")


# ============================================================
# CHAPTER
# ============================================================

chapters = ChapterManager()

chapter_number = 5

chapter = chapters.get_chapter(
    chapter_number
)

if chapter is None:

    print(
        f"Chapter {chapter_number} not found."
    )

    raise SystemExit


text = getattr(
    chapter,
    "draft",
    ""
)

if not text:

    print(
        "Chapter draft is empty."
    )

    raise SystemExit


print()
print(
    f"Chapter: {chapter_number}"
)

print(
    f"Title: {chapter.title}"
)

print(
    f"Words: {chapter.word_count}"
)

print(
    f"Characters: {len(text)}"
)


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
# CRITIC
# ============================================================

critic = WritingCritic(
    ai_manager
)


print()
print("Running chapter critique...")
print()


critique = critic.critique_chapter(
    chapter
)


print()
print(
    f"Critique Score: "
    f"{critique.overall_score} / 10"
)


# ============================================================
# REVISION ASSISTANT
# ============================================================

assistant = RevisionAssistant(
    ai_manager
)


# ============================================================
# TEST SAMPLE
# ============================================================

sample = text[:3000]


print()
print(
    "Preparing AI revision..."
)

print(
    f"Revision sample: "
    f"{len(sample)} characters"
)


revised = assistant.revise_from_critique(
    sample,
    critique
)


# ============================================================
# EXPORT
# ============================================================

exporter = RevisionExporter()


original_path = exporter.save_original(
    chapter,
    sample
)

revised_path = exporter.save_revised(
    chapter,
    revised
)

report_path = exporter.save_report(
    chapter,
    critique,
    revised
)


# ============================================================
# DISPLAY
# ============================================================

print()
print("========================================")
print("REVISION COMPLETE")
print("========================================")

print()
print(
    "Original:",
    original_path
)

print(
    "Revised:",
    revised_path
)

print(
    "Report:",
    report_path
)

print()
print(
    "IMPORTANT:"
)

print(
    "The original manuscript was NOT modified."
)

print()
print("========================================")
print("TEST COMPLETE")
print("========================================")