from context.project_context import ProjectContext
from prompts.prompt_builder import PromptBuilder

context = ProjectContext()

context.project = "ELIRA Novel"

context.genre = "Fantasy"

context.chapter = 5

context.summary = "John escaped the prison."

context.characters = [
    "John",
    "Alice"
]

context.locations = [
    "Lumina"
]

context.world = "Aetheria"

context.timeline = [
    "John meets Alice",
    "War begins"
]

context.style = {
    "tone": "Dark Fantasy",
    "pov": "First Person",
    "tense": "Past"
}

context.notes = [
    "John is afraid of heights."
]

context.memories = [
    "John is afraid of heights.",
    "John met Alice in Aetheria."
]

context.unresolved_threads = [
    "Who betrayed the king?"
]

builder = PromptBuilder()

prompt = builder.build(
    context,
    "Continue Chapter 5."
)

print(prompt)