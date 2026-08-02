import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.character import Character


class CharacterManager:
    """
    Manages all characters inside a creative project.
    """

    def __init__(self):
        self.characters = {}

    def create_character(self, name, age=0, gender=""):
        if name in self.characters:
            print(f"Character '{name}' already exists.")
            return self.characters[name]

        character = Character(
            name=name,
            age=age,
            gender=gender
        )

        self.characters[name] = character

        return character

    def get_character(self, name):
        return self.characters.get(name)

    def list_characters(self):
        return list(self.characters.keys())

    def delete_character(self, name):
        if name in self.characters:
            del self.characters[name]