class StructuralEditor:
    """
    Reviews story structure.
    """

    def review(self, text: str):
        return {
            "editor": "Structural Editor",
            "status": "Reviewed",
            "feedback": [
                "Check pacing.",
                "Check plot flow.",
                "Check chapter transitions."
            ],
            "text": text
        }