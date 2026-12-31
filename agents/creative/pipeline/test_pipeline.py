from schemas.pipeline_context import PipelineContext

from pipeline.pipeline import Pipeline

from pipeline.context_stage import ContextStage
from pipeline.prompt_stage import PromptStage
from pipeline.inference_stage import InferenceStage
from pipeline.style_stage import StyleStage
from pipeline.editing_stage import EditingStage
from pipeline.documentation_stage import DocumentationStage
from pipeline.continuity_stage import ContinuityStage
from pipeline.chapter_save_stage import ChapterSaveStage

from context.context_builder import ContextBuilder
from continuity.continuity_engine import ContinuityEngine
from creative_manager import CreativeManager
from chapter.chapter_manager import ChapterManager
from character.character_manager import CharacterManager
from world.world_builder import WorldBuilder
from timeline.timeline_manager import TimelineManager
from style.style_guardian import StyleGuardian
from documentation.documentation_engine import DocumentationEngine
from manuscript.manuscript import Manuscript
from manuscript.exporter import ManuscriptExporter

from creative_memory.memory_manager import MemoryManager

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


# ============================================================
# 1. CREATE CREATIVE PROJECT MANAGERS
# ============================================================

projects = CreativeManager()

projects.create_project(
    "ELIRA Novel",
    "Fantasy"
)


chapters = ChapterManager()

chapter5 = chapters.create_chapter(
    5,
    "The Escape"
)


# ============================================================
# 2. CREATE CHARACTERS
# ============================================================

characters = CharacterManager()

characters.create_character(
    "John",
    24,
    "Male"
)

characters.create_character(
    "Alice",
    22,
    "Female"
)


# ============================================================
# 3. CREATE WORLD
# ============================================================

world = WorldBuilder()

world.create_world(
    "Aetheria"
)


# ============================================================
# 4. CREATE TIMELINE
# ============================================================

timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice"
)

timeline.add_event(
    chapter=5,
    title="John escapes the prison"
)


# ============================================================
# 5. CREATE STYLE
# ============================================================

style = StyleGuardian()

style.set_style(
    tone="Dark Fantasy",
    pov="First Person",
    tense="Past"
)


# ============================================================
# 6. CREATE DOCUMENTATION
# ============================================================

documentation = DocumentationEngine()

manuscript = Manuscript(
    title="ELIRA Novel",
    author="Vyankatesh Nilesh Kale",
    genre="Dark Fantasy"
)

manuscript_exporter = ManuscriptExporter()

documentation.add_note(
    "Character",
    "John is afraid of heights."
)

# ============================================================
# 7. CREATE MEMORY SYSTEM
# ============================================================

memory = MemoryManager()

from creative_memory.memory import Memory


memory.add_long(
    Memory(
        category="Character",
        title="John's Fear",
        content="John is afraid of heights.",
        source="Character Notes",
        importance=8,
        tags=["John", "fear", "heights"]
    )
)


memory.add_long(
    Memory(
        category="Relationship",
        title="John Meets Alice",
        content="John met Alice in Aetheria.",
        source="Story",
        importance=7,
        tags=["John", "Alice", "Aetheria"]
    )
)


# ============================================================
# 8. BUILD PROJECT CONTEXT
# ============================================================

context_builder = ContextBuilder(
    project_manager=projects,
    chapter_manager=chapters,
    character_manager=characters,
    world_builder=world,
    timeline_manager=timeline,
    style_guardian=style,
    documentation_engine=documentation,
    memory_manager=memory
)


# ============================================================
# 9. CREATE CONTINUITY ENGINE
# ============================================================

continuity = ContinuityEngine(
    character_manager=characters,
    world_builder=world,
    timeline_manager=timeline
)


# ============================================================
# 10. CREATE MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()


# ============================================================
# 11. REGISTER OPENROUTER MODELS
# ============================================================

openrouter_registrar = OpenRouterRegistrar()

openrouter_count = openrouter_registrar.register(
    model_registry
)

print()
print(
    "Registered OpenRouter Free Models:",
    openrouter_count
)


# ============================================================
# 12. REGISTER GEMINI MODEL
# ============================================================

gemini_registrar = GeminiRegistrar()

gemini_count = gemini_registrar.register(
    model_registry
)

print(
    "Registered Gemini Models:",
    gemini_count
)


# ============================================================
# 13. REGISTER GROQ MODEL
# ============================================================

groq_registrar = GroqRegistrar()

groq_count = groq_registrar.register(
    model_registry
)

print(
    "Registered Groq Models:",
    groq_count
)


# ============================================================
# 14. REGISTER HUGGING FACE MODELS
# ============================================================

huggingface_registrar = HuggingFaceRegistrar()

huggingface_count = huggingface_registrar.register(
    model_registry
)

print(
    "Registered Hugging Face Models:",
    huggingface_count
)


# ============================================================
# 15. CREATE PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()


# ============================================================
# 16. REGISTER OPENROUTER PROVIDER
# ============================================================

provider_registry.register(
    OpenRouterProvider()
)


# ============================================================
# 17. REGISTER GEMINI PROVIDER
# ============================================================

provider_registry.register(
    GeminiProvider()
)


# ============================================================
# 18. REGISTER GROQ PROVIDER
# ============================================================

provider_registry.register(
    GroqProvider()
)


# ============================================================
# 19. REGISTER HUGGING FACE PROVIDER
# ============================================================

provider_registry.register(
    HuggingFaceProvider()
)


# ============================================================
# 20. CREATE AI MANAGER
# ============================================================

ai_manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# 21. CREATE PIPELINE
# ============================================================

pipeline = Pipeline()


pipeline.add_stage(
    ContextStage(
        context_builder
    )
)


pipeline.add_stage(
    PromptStage()
)


pipeline.add_stage(
    InferenceStage(
        ai_manager
    )
)


pipeline.add_stage(
    StyleStage(
        style
    )
)


pipeline.add_stage(
    ContinuityStage(
        continuity
    )
)


pipeline.add_stage(
    EditingStage()
)


pipeline.add_stage(
    DocumentationStage()
)


pipeline.add_stage(
    ChapterSaveStage(
        chapters,
        memory,
        manuscript
    )
)


# ============================================================
# 22. CREATE USER REQUEST
# ============================================================

context = PipelineContext(
    user_request=(
        "Continue Chapter 5. "
        "Write exactly one paragraph."
    ),
    project="ELIRA Novel"
)


# ============================================================
# 23. RUN PIPELINE
# ============================================================

print()
print("========================================")
print("RUNNING ELIRA CREATIVE PIPELINE")
print("========================================")

result = pipeline.run(
    context
)


# ============================================================
# 24. DISPLAY PROJECT CONTEXT
# ============================================================

print()
print("========================================")
print("PROJECT CONTEXT")
print("========================================")

print(
    "Project:",
    result.project_context.project
)

print(
    "Genre:",
    result.project_context.genre
)

print(
    "Current Chapter:",
    result.project_context.chapter
)

print(
    "Characters:",
    result.project_context.characters
)

print(
    "World:",
    result.project_context.world
)

print(
    "Timeline:",
    result.project_context.timeline
)

print(
    "Style:",
    result.project_context.style
)

print(
    "Memories:",
    result.project_context.memories
)

print(
    "Notes:",
    result.project_context.notes
)


# ============================================================
# 25. DISPLAY PROMPT
# ============================================================

print()
print("========================================")
print("FINAL PROMPT")
print("========================================")

print(
    result.prompt
)


# ============================================================
# 26. DISPLAY AI RESPONSE
# ============================================================

print()
print("========================================")
print("AI RESPONSE")
print("========================================")

print(
    result.response
)


# ============================================================
# 27. DISPLAY STYLE REPORT
# ============================================================

print()
print("========================================")
print("STYLE REPORT")
print("========================================")

print(
    result.style_report
)


# ============================================================
# 28. DISPLAY CONTINUITY REPORT
# ============================================================

print()
print("========================================")
print("CONTINUITY REPORT")
print("========================================")

print(
    result.continuity_report
)


# ============================================================
# 29. DISPLAY DOCUMENTATION
# ============================================================

print()
print("========================================")
print("DOCUMENTATION")
print("========================================")

print(
    result.documentation
)


# ============================================================
# 30. COMPLETE
# ============================================================

print()
print("========================================")
print("PIPELINE COMPLETE")
print("========================================")