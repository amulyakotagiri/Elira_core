import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.character import Character
from storage.json_storage import JSONStorage
from storage.paths import Paths
from storage.serializer import Serializer


class CharacterManager:
    """
    Manages all characters inside a creative project.

    Characters are persisted per project in:
        data/projects/<project_name>/characters.json
    """

    def __init__(self):
        self.characters = {}
        self.current_project = None
        self.storage = JSONStorage()

    def set_project(self, project_name):
        """
        Switch to a project and load its persisted characters.
        """
        self.current_project = project_name
        self.characters = {}
        self._load()

    def _characters_file(self):
        if not self.current_project:
            return None

        return (
            Paths.project(self.current_project)
            / "characters.json"
        )

    def _load(self):
        path = self._characters_file()

        if path is None or not self.storage.exists(str(path)):
            return

        data = self.storage.load(str(path))

        if not isinstance(data, dict):
            return

        for name, character_data in data.items():
            self.characters[name] = Serializer.deserialize(
                character_data,
                Character
            )

    def _save(self):
        path = self._characters_file()

        if path is None:
            return

        data = {
            name: Serializer.serialize(character)
            for name, character in self.characters.items()
        }

        self.storage.save(
            str(path),
            data
        )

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

        self._save()

        return character

    def save_character(self, name=None, character=None):
        """
        Persist a character after its fields have been modified.
        """

        if character is not None:
            name = character.name

        if not name:
            raise ValueError(
                "Character name is required."
            )

        if name not in self.characters:
            raise ValueError(
                f"Character '{name}' does not exist."
            )

        if character is not None:
            self.characters[name] = character

        self._save()

        return self.characters[name]

    def get_character(self, name):
        return self.characters.get(name)

    def list_characters(self):
        return list(self.characters.keys())

    def delete_character(self, name):
        if name in self.characters:
            del self.characters[name]
            self._save()
