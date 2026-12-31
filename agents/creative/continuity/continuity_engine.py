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
            return f"âœ“ Character '{name}' exists."

        return f"âœ— Character '{name}' not found."

    def check_world(self, world_name):

        if self.world_builder.get_world(world_name):
            return f"âœ“ World '{world_name}' exists."

        return f"âœ— World '{world_name}' not found."

    def check_timeline(self):

        events = self.timeline_manager.get_events()

        if len(events) == 0:
            return "No timeline events."

        return f"{len(events)} timeline events found."

    def check_story(self):

        timeline_result = self.check_timeline()

        report = {
            "status": "OK",
            "timeline": timeline_result,
            "characters": [],
            "world": None
        }

        # Check all registered characters
        for name in self.character_manager.list_characters():
            report["characters"].append(
                self.check_character(name)
            )

        # Check all registered worlds
        for world_name in self.world_builder.list_worlds():
            report["world"] = self.check_world(world_name)

        print("\n========== Story Report ==========\n")

        print(timeline_result)

        for character in report["characters"]:
            print(character)

        if report["world"]:
            print(report["world"])

        print("\n==================================")

        return report