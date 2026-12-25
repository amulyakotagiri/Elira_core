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
from writing.revision_engine import RevisionEngine


print()
print("========================================")
print("ELIRA REVISION ENGINE TEST")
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


chapter_text = getattr(
    chapter,
    "draft",
    ""
)

if not isinstance(
    chapter_text,
    str
):

    chapter_text = str(
        chapter_text or ""
    )

chapter_text = chapter_text.strip()


print()
print(
    f"Chapter: {chapter_number}"
)

print(
    f"Title: {chapter.title}"
)

print(
    f"Original words: {len(chapter_text.split())}"
)

print(
    f"Original characters: {len(chapter_text)}"
)


if not chapter_text:

    print(
        "ERROR: Chapter draft is empty."
    )

    raise SystemExit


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
# CREATE CRITIQUE
# ============================================================

critic = WritingCritic(
    ai_manager
)

print()
print(
    "Generating critique..."
)
print()

critique = critic.critique_chapter(
    chapter
)

if critique is None:

    print(
        "ERROR: Critic returned no result."
    )

    raise SystemExit


print()
print(
    "Critique score:",
    critique.overall_score
)

print(
    "Weaknesses:",
    len(critique.weaknesses)
)

print(
    "Suggestions:",
    len(critique.suggestions)
)


# ============================================================
# REVISION ENGINE
# ============================================================

revision_engine = RevisionEngine(
    ai_manager
)

print()
print(
    "Sending Chapter 5 to Revision Engine..."
)
print()

result = revision_engine.revise_chapter(
    chapter,
    critique
)


# ============================================================
# RESULT
# ============================================================

if result is None:

    print(
        "ERROR: Revision Engine returned None."
    )

    raise SystemExit


print()
print("========================================")
print("REVISION RESULT")
print("========================================")

print()
print(
    "Success:",
    result.success
)

print(
    "Original words:",
    len(
        result.original_text.split()
    )
)

print(
    "Revised words:",
    len(
        result.revised_text.split()
    )
)

print(
    "Original characters:",
    len(
        result.original_text
    )
)

print(
    "Revised characters:",
    len(
        result.revised_text
    )
)

print()
print("IMPROVEMENT FOCUS")

for item in result.improvement_focus:

    print(
        "-",
        item
    )

print()
print("CHANGES REQUESTED")

for item in result.changes:

    print(
        "-",
        item
    )


print()
print("========================================")
print("REVISED CHAPTER PREVIEW")
print("========================================")

print()

preview = result.revised_text[:3000]

print(
    preview
)

print()
print("========================================")
print("REVISION ENGINE TEST COMPLETE")
print("========================================")
