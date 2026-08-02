import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from character.character_manager import CharacterManager
from world.world_builder import WorldBuilder
from timeline.timeline_manager import TimelineManager


class ContinuityEngine:
    """
    Checks story consistency.
    """

    def __init__(
        self,
        character_manager: CharacterManager,
        world_builder: WorldBuilder,
        timeline_manager: TimelineManager,
    ):
        self.character_manager = character_manager
        self.world_builder = world_builder
        self.timeline_manager = timeline_manager

    def check_character(self, name):

        if self.character_manager.get_character(name):

            return f"✓ Character '{name}' exists."

        return f"✗ Character '{name}' not found."

    def check_world(self, world_name):

        if self.world_builder.get_world(world_name):

            return f"✓ World '{world_name}' exists."

        return f"✗ World '{world_name}' not found."

    def check_timeline(self):

        events = self.timeline_manager.get_events()

        if len(events) == 0:

            return "No timeline events."

        return f"{len(events)} timeline events found."

    def check_story(self):

        print("\n========== Story Report ==========\n")

        print(self.check_timeline())

        print("\n==================================")