class IntentDetector:
    """
    Detects what the user wants the Creative Director to do.
    """

    def detect(self, task: str) -> str:
        task = task.lower()

        if "brainstorm" in task:
            return "brainstorm"

        elif "write" in task:
            return "write"

        elif "edit" in task:
            return "edit"

        elif "research" in task:
            return "research"

        elif "document" in task:
            return "documentation"

        else:
            return "general"