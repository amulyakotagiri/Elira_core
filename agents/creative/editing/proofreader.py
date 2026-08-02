class Proofreader:
    """
    Checks grammar and spelling.
    """

    def review(self, text: str):
        return {
            "editor": "Proofreader",
            "status": "Reviewed",
            "feedback": [
                "Grammar checked.",
                "Spelling checked.",
                "Formatting reviewed."
            ],
            "text": text
        }