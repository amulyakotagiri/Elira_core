from character.character_manager import CharacterManager
from world.world_builder import WorldBuilder
from timeline.timeline_manager import TimelineManager
from continuity.continuity_engine import ContinuityEngine


characters = CharacterManager()

characters.create_character(
    name="John",
    age=24,
    gender="Male"
)

characters.create_character(
    name="Alice",
    age=22,
    gender="Female"
)


world = WorldBuilder()

world.create_world("Aetheria")


timeline = TimelineManager()

timeline.add_event(
    chapter=1,
    title="John meets Alice"
)

timeline.add_event(
    chapter=2,
    title="War begins"
)


engine = ContinuityEngine(
    characters,
    world,
    timeline
)


print(engine.check_character("John"))
print(engine.check_character("Mike"))

print(engine.check_world("Aetheria"))
print(engine.check_world("Earth"))

print(engine.check_timeline())

engine.check_story()