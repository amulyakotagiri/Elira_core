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
from writing.revision_plan import RevisionPlanner


print()
print("========================================")
print("ELIRA REVISION PLANNER TEST")
print("========================================")


# ============================================================
# LOAD CHAPTER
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
    f"Words: {len(chapter_text.split())}"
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
# GENERATE CRITIQUE
# ============================================================

print()
print(
    "Generating critique..."
)
print()

critic = WritingCritic(
    ai_manager
)

critique = critic.critique_chapter(
    chapter
)

if critique is None:

    print(
        "ERROR: Critique generation failed."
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
# CREATE REVISION PLAN
# ============================================================

print()
print(
    "Creating controlled revision plan..."
)
print()

planner = RevisionPlanner(
    ai_manager
)

plan = planner.create_plan(
    chapter,
    critique
)


# ============================================================
# RESULT
# ============================================================

print()
print("========================================")
print("REVISION PLAN")
print("========================================")


print()
print("Success:")
print(
    plan.success
)


print()
print("PRIORITIES")

for item in plan.priorities:

    print(
        "-",
        item
    )


print()
print("PROBLEMS")

for item in plan.problems:

    print(
        "-",
        item
    )


print()
print("ACTIONS")

for item in plan.actions:

    print(
        "-",
        item
    )


print()
print("DIALOGUE CHANGES")

for item in plan.dialogue_changes:

    print(
        "-",
        item
    )


print()
print("CHARACTER CHANGES")

for item in plan.character_changes:

    print(
        "-",
        item
    )


print()
print("PROSE CHANGES")

for item in plan.prose_changes:

    print(
        "-",
        item
    )


print()
print("PACING CHANGES")

for item in plan.pacing_changes:

    print(
        "-",
        item
    )


print()
print("========================================")
print("REVISION PLAN TEST COMPLETE")
print("========================================")
