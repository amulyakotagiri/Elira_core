class DocumentationEngine:
    """
    Stores project documentation and notes.
    """

    def __init__(self):
        self.notes = []

    def add_note(self, category: str, text: str):
        self.notes.append({
            "category": category,
            "text": text
        })

    def get_notes(self):
        return self.notes

    def get_notes_by_category(self, category: str):
        return [
            note for note in self.notes
            if note["category"] == category
        ]

    def summary(self):
        return {
            "total_notes": len(self.notes),
            "categories": list({
                note["category"]
                for note in self.notes
            })
        }