import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.world import World


class WorldBuilder:
    """
    Manages fictional worlds.
    """

    def __init__(self):
        self.worlds = {}

    def create_world(self, name):

        if name in self.worlds:
            print(f"World '{name}' already exists.")
            return self.worlds[name]

        world = World(name=name)

        self.worlds[name] = world

        return world

    def get_world(self, name):
        return self.worlds.get(name)

    def list_worlds(self):
        return list(self.worlds.keys())

    def delete_world(self, name):

        if name in self.worlds:
            del self.worlds[name]