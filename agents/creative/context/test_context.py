from context.context_builder import ContextBuilder

from creative_manager import CreativeManager

from character.character_manager import CharacterManager

from world.world_builder import WorldBuilder

from timeline.timeline_manager import TimelineManager

from style.style_guardian import StyleGuardian

from documentation.documentation_engine import DocumentationEngine

from chapter.chapter_manager import ChapterManager

from creative_memory.memory import Memory

from creative_memory.memory_manager import MemoryManager


# --------------------------------
# Project
# --------------------------------

projects = CreativeManager()

projects.create_project(
    "ELIRA Novel",
    "Fantasy"
)


# --------------------------------
# Characters
# --------------------------------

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


# --------------------------------
# World
# --------------------------------

world = WorldBuilder()

world.create_world(
    "Aetheria"
)


# --------------------------------
# Timeline
# --------------------------------

timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice"
)


# --------------------------------
# Style
# --------------------------------

style = StyleGuardian()

style.set_style(
    tone="Dark Fantasy"
)


# --------------------------------
# Documentation
# --------------------------------

docs = DocumentationEngine()

docs.add_note(
    "Character",
    "John is afraid of heights."
)


# --------------------------------
# Chapter
# --------------------------------

chapters = ChapterManager()


# --------------------------------
# Memory
# --------------------------------

memory_manager = MemoryManager()

memory_manager.add_long(
    Memory(
        category="Character",
        title="John fear",
        content="John is afraid of heights.",
        source="test"
    )
)

memory_manager.add_long(
    Memory(
        category="Story",
        title="John and Alice",
        content="John met Alice in Aetheria.",
        source="test"
    )
)


# --------------------------------
# Context Builder
# --------------------------------

builder = ContextBuilder(
    projects,
    chapters,
    characters,
    world,
    timeline,
    style,
    docs,
    memory_manager
)


# --------------------------------
# Build Context
# --------------------------------

context = builder.build(
    "ELIRA Novel",
    "John heights"
)


# --------------------------------
# Output
# --------------------------------

print()

print("PROJECT")
print(context.project)

print()

print("GENRE")
print(context.genre)

print()

print("CHARACTERS")
print(context.characters)

print()

print("WORLD")
print(context.world)

print()

print("MEMORIES")

for memory in context.memories:

    print("-", memory)