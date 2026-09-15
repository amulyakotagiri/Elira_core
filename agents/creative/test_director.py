from creative_director import CreativeDirector

from character.character_manager import CharacterManager
from world.world_builder import WorldBuilder
from timeline.timeline_manager import TimelineManager
from continuity.continuity_engine import ContinuityEngine


characters = CharacterManager()

characters.create_character(
    "John",
    24,
    "Male"
)


world = WorldBuilder()

world.create_world(
    "Aetheria"
)


timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice"
)


continuity = ContinuityEngine(
    characters,
    world,
    timeline
)


director = CreativeDirector()

# --------------------------------------------------
# CREATE / SELECT PROJECT
# --------------------------------------------------

director.create_project(
    "Creative Director Test",
    "Fantasy"
)

# --------------------------------------------------
# ATTACH TEST CONTINUITY
# --------------------------------------------------

director.attach_continuity(
    continuity
)

# --------------------------------------------------
# RUN CREATIVE DIRECTOR
# --------------------------------------------------

output = director.handle(
    "John opened the ancient temple."
)

print()
print(output)
print()

print(
    director.documentation.get_notes()
)
