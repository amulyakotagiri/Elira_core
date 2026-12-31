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
from writing.critique_exporter import CritiqueExporter

from creative_memory.memory_manager import MemoryManager
from author_growth.growth_manager import GrowthManager


print()
print("========================================")
print("ELIRA MANUSCRIPT CHAPTER CRITIC")
print("========================================")


# ============================================================
# CHAPTER MANAGER
# ============================================================

chapters = ChapterManager()

available = chapters.list_chapters()

print()
print("Available chapters:", available)


# ============================================================
# SELECT CHAPTER
# ============================================================

chapter_number = 5

chapter = chapters.get_chapter(
    chapter_number
)

if chapter is None:
    print()
    print(
        f"Chapter {chapter_number} was not found."
    )
    raise SystemExit


# ============================================================
# VERIFY CHAPTER CONTENT
# ============================================================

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
    f"Critiquing Chapter {chapter_number}"
)

print(
    f"Title: {chapter.title}"
)

print(
    f"Words: {chapter.word_count}"
)

print(
    f"Draft characters: {len(chapter_text)}"
)

print(
    "Draft available:",
    bool(chapter_text)
)


if not chapter_text:

    print()
    print("ERROR: Chapter draft is empty.")
    print(
        "ChapterManager returned the chapter "
        "without its draft content."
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
# WRITING CRITIC
# ============================================================

critic = WritingCritic(
    ai_manager
)


# ============================================================
# VERIFY CRITIC CAN READ THE CHAPTER
# ============================================================

critic_text = critic._get_chapter_content(
    chapter
)

print(
    "Critic content characters:",
    len(critic_text)
)

if not critic_text:

    print()
    print(
        "ERROR: WritingCritic could not read "
        "the chapter draft."
    )

    raise SystemExit


# ============================================================
# RUN CRITIQUE
# ============================================================

print()
print(
    f"Sending Chapter {chapter_number} to AI critic..."
)
print()

result = critic.critique_chapter(
    chapter
)


# ============================================================
# VERIFY CRITIQUE RESULT
# ============================================================

if result is None:

    print()
    print(
        "ERROR: WritingCritic returned no critique."
    )

    raise SystemExit


# ============================================================
# EXPORT CRITIQUE
# ============================================================

exporter = CritiqueExporter()

report_path = exporter.export(
    chapter,
    result
)


# ============================================================
# AUTHOR GROWTH + MEMORY
# ============================================================

print()
print("Updating author growth memory...")

memory_manager = MemoryManager()

growth_manager = GrowthManager(
    memory_manager
)

growth_profile = growth_manager.process_critique(
    result,
    chapter_number=chapter_number
)

print(
    "Author growth updated."
)

print(
    "Critiques recorded:",
    growth_profile.critique_count
)

print(
    "Growth weaknesses:",
    len(growth_profile.weaknesses)
)

print(
    "Recurring issues:",
    len(growth_profile.recurring_issues)
)

print(
    "Growth priorities:",
    len(growth_profile.priorities)
)

print(
    "SQLite memories:",
    memory_manager.database.count()
)

print(
    "pgvector embeddings:",
    memory_manager.vector_store.count()
)


# ============================================================
# DISPLAY RESULT
# ============================================================

print()
print("========================================")
print("CHAPTER CRITIQUE")
print("========================================")

print()
print(
    f"Overall Score: "
    f"{result.overall_score} / 10"
)

print()
print("STRENGTHS")

for item in result.strengths:
    print(f"- {item}")


print()
print("WEAKNESSES")

for item in result.weaknesses:
    print(f"- {item}")


print()
print("PACING")
print(result.pacing)


print()
print("CHARACTER")
print(result.character)


print()
print("DIALOGUE")
print(result.dialogue)


print()
print("PROSE")
print(result.prose)


print()
print("WORLD-BUILDING")
print(result.world_building)


print()
print("CONSISTENCY")
print(result.consistency)


print()
print("ACTIONABLE SUGGESTIONS")

for item in result.suggestions:
    print(f"- {item}")


print()
print("AUTHOR GROWTH")
print(result.author_growth)


print()
print("========================================")
print("CRITIQUE REPORT SAVED")
print("========================================")

print(
    report_path
)


print()
print("========================================")
print("AUTHOR GROWTH MEMORY UPDATED")
print("========================================")

print(
    "Growth profile:",
    growth_profile.summary()
)


print()
print("TEST COMPLETE")
print("========================================")

