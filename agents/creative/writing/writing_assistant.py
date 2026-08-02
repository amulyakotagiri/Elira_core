class WritingAssistant:
    """
    Assists with writing creative content.
    """

    def continue_scene(self, prompt: str) -> str:
        return f"[Continue Scene]\n{prompt}"

    def rewrite(self, text: str) -> str:
        return f"[Rewritten]\n{text}"

    def improve_dialogue(self, dialogue: str) -> str:
        return f"[Improved Dialogue]\n{dialogue}"

    def describe_location(self, location: str) -> str:
        return (
            f"The location '{location}' is vivid, atmospheric, "
            f"and ready for further world-building."
        )