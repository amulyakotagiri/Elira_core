class DevelopmentalEditor:
    """
    Reviews story development.
    """

    def review(self, text: str):
        return {
            "editor": "Developmental Editor",
            "status": "Reviewed",
            "feedback": [
                "Character growth looks consistent.",
                "Theme is maintained.",
                "Emotion can be strengthened."
            ],
            "text": text
        }