from context.context_builder import ContextBuilder

from creative_manager import CreativeManager

from character.character_manager import CharacterManager

from world.world_builder import WorldBuilder

from timeline.timeline_manager import TimelineManager

from style.style_guardian import StyleGuardian

from documentation.documentation_engine import DocumentationEngine

from chapter.chapter_manager import ChapterManager


projects = CreativeManager()

projects.create_project(
    "ELIRA Novel",
    "Fantasy"
)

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

world = WorldBuilder()

world.create_world("Aetheria")

timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice"
)

style = StyleGuardian()

style.set_style(
    tone="Dark Fantasy"
)

docs = DocumentationEngine()

docs.add_note(
    "Character",
    "John is afraid of heights."
)

chapters = ChapterManager()

builder = ContextBuilder(
    projects,
    chapters,
    characters,
    world,
    timeline,
    style,
    docs
)

context = builder.build(
    "ELIRA Novel"
)

print(context)