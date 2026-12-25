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
from writing.controlled_editor import ControlledChapterEditor


print()
print("========================================")
print("ELIRA CONTROLLED EDITOR TEST")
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

original_words = len(
    chapter_text.split()
)

original_characters = len(
    chapter_text
)


print()
print(
    f"Chapter: {chapter_number}"
)

print(
    f"Title: {chapter.title}"
)

print(
    f"Original words: {original_words}"
)

print(
    f"Original characters: {original_characters}"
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
# STEP 1 — CRITIQUE
# ============================================================

print()
print("STEP 1: GENERATING CRITIQUE")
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
# STEP 2 — REVISION PLAN
# ============================================================

print()
print("STEP 2: CREATING REVISION PLAN")
print()

planner = RevisionPlanner(
    ai_manager
)

plan = planner.create_plan(
    chapter,
    critique
)

if not plan.success:

    print(
        "ERROR: Revision plan generation failed."
    )

    raise SystemExit


print(
    "Revision plan:",
    "OK"
)

print(
    "Priorities:",
    len(plan.priorities)
)

print(
    "Problems:",
    len(plan.problems)
)

print(
    "Actions:",
    len(plan.actions)
)


# ============================================================
# STEP 3 — CONTROLLED EDIT
# ============================================================

print()
print("STEP 3: CONTROLLED CHAPTER EDIT")
print()

editor = ControlledChapterEditor(
    ai_manager
)

result = editor.edit_chapter(
    chapter,
    plan
)


# ============================================================
# RESULT
# ============================================================

print()
print("========================================")
print("CONTROLLED EDIT RESULT")
print("========================================")

print()
print(
    "Success:",
    result.success
)

print(
    "Original words:",
    result.original_words
)

print(
    "Edited words:",
    result.revised_words
)

print(
    "Length ratio:",
    f"{result.length_ratio:.3f}"
)

print(
    "Original characters:",
    len(result.original_text)
)

print(
    "Edited characters:",
    len(result.revised_text)
)


# ============================================================
# SAVE ONLY IF SUCCESSFUL
# ============================================================

if result.success:

    output_path = (
        "output/revisions/"
        "Chapter_5_The_Escape_Revised.md"
    )

    import os

    os.makedirs(
        "output/revisions",
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            result.revised_text
        )

    print()
    print(
        "REVISED CHAPTER SAVED:"
    )

    print(
        output_path
    )

else:

    print()
    print(
        "REVISION WAS REJECTED."
    )

    print(
        "Original Chapter 5 remains unchanged."
    )


# ============================================================
# PREVIEW
# ============================================================

print()
print("========================================")
print("EDITED CHAPTER PREVIEW")
print("========================================")

print()

print(
    result.revised_text[:3000]
)

print()
print("========================================")
print("CONTROLLED EDITOR TEST COMPLETE")
print("========================================")
