import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.world import World
from storage.json_storage import JSONStorage
from storage.paths import Paths
from storage.serializer import Serializer


class WorldBuilder:
    """
    Manages fictional worlds inside a creative project.

    Worlds are persisted per project in:
        data/projects/<project_name>/worlds.json
    """

    def __init__(self):
        self.worlds = {}
        self.current_project = None
        self.storage = JSONStorage()

    def set_project(self, project_name):
        """
        Select the active creative project and load its worlds.
        """
        self.current_project = project_name
        self.worlds = {}
        self._load()

    def _worlds_file(self):
        """
        Return the persistence file for the active project.
        """
        if not self.current_project:
            return None

        return Paths.project(self.current_project) / "worlds.json"

    def _load(self):
        """
        Load all worlds for the active project.
        """
        path = self._worlds_file()

        if path is None or not self.storage.exists(str(path)):
            return

        data = self.storage.load(str(path))

        if not isinstance(data, dict):
            return

        for name, world_data in data.items():
            self.worlds[name] = Serializer.deserialize(
                world_data,
                World
            )

    def _save(self):
        """
        Save all worlds for the active project.
        """
        path = self._worlds_file()

        if path is None:
            return

        data = {
            name: Serializer.serialize(world)
            for name, world in self.worlds.items()
        }

        self.storage.save(str(path), data)

    def create_world(self, name):
        """
        Create a new world.
        """
        if name in self.worlds:
            print(f"World '{name}' already exists.")
            return self.worlds[name]

        world = World(name=name)

        self.worlds[name] = world
        self._save()

        return world

    def save_world(self, name=None, world=None):
        """
        Persist an existing world.

        Can be called as:
            save_world(name="My World")
        or:
            save_world(world=my_world)
        """
        if world is not None:
            name = world.name

        if not name:
            raise ValueError("World name is required.")

        if name not in self.worlds:
            raise ValueError(f"World '{name}' does not exist.")

        if world is not None:
            self.worlds[name] = world

        self._save()

        return self.worlds[name]

    def get_world(self, name):
        """
        Get a world by name.
        """
        return self.worlds.get(name)

    def list_worlds(self):
        """
        Return all world names in the active project.
        """
        return list(self.worlds.keys())

    def delete_world(self, name):
        """
        Delete a world from the active project.
        """
        if name in self.worlds:
            del self.worlds[name]
            self._save()
