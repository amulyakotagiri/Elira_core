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

from writing.paragraph_ai_editor import ParagraphAIEditor


print()
print("========================================")
print("ELIRA CHAPTER 5 PARAGRAPH AI EDITOR")
print("========================================")


# ============================================================
# CHAPTER
# ============================================================

chapter = ChapterManager().get_chapter(5)

if chapter is None:
    print("ERROR: Chapter 5 not found.")
    raise SystemExit


paragraphs = [
    p.strip()
    for p in chapter.draft.strip().split("\n\n")
    if p.strip()
]


print()
print("Total paragraphs:", len(paragraphs))


# ============================================================
# AI REGISTRIES
# ============================================================

model_registry = ModelRegistry()

OpenRouterRegistrar().register(model_registry)
GeminiRegistrar().register(model_registry)
GroqRegistrar().register(model_registry)
HuggingFaceRegistrar().register(model_registry)


provider_registry = ProviderRegistry()

provider_registry.register(OpenRouterProvider())
provider_registry.register(GeminiProvider())
provider_registry.register(GroqProvider())
provider_registry.register(HuggingFaceProvider())


ai_manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# EDITOR
# ============================================================

editor = ParagraphAIEditor(
    ai_manager
)


# ============================================================
# TEST PARAGRAPHS 19, 20, 21
# ============================================================

for number in [19, 20, 21]:

    paragraph = paragraphs[number - 1]

    print()
    print("========================================")
    print(f"PARAGRAPH {number}")
    print("========================================")

    print()
    print("Original words:")
    print(len(paragraph.split()))

    print()
    print("Sending to AI editor...")
    print()

    result = editor.edit(
        paragraph,
        focus=(
            "Remove repetitive wording while preserving "
            "the scene, characters, POV, chronology, "
            "dark-fantasy atmosphere, and important details. "
            "Do not add new events. Rewrite only the existing "
            "paragraph. Keep approximately the same length."
        )
    )

    print()
    print("SUCCESS:", result.success)

    print()
    print("Original words:")
    print(len(result.original_text.split()))

    print()
    print("Revised words:")
    print(len(result.revised_text.split()))

    print()
    print("REVISED PARAGRAPH")
    print("----------------------------------------")
    print(result.revised_text)

print()
print("========================================")
print("CHAPTER 5 PARAGRAPH AI TEST COMPLETE")
print("========================================")