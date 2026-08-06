from character.character_manager import CharacterManager


manager = CharacterManager()

manager.create_character(
    name="John",
    age=24,
    gender="Male"
)

manager.create_character(
    name="Alice",
    age=22,
    gender="Female"
)

print(manager.list_characters())

print(manager.get_character("John"))