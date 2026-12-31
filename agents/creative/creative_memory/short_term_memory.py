from creative_memory.memory import Memory


class ShortTermMemory:
    """
    Stores information for the current writing session.
    """

    def __init__(self):

        self.memories = []

    def add(self, memory: Memory):

        self.memories.append(memory)

    def all(self):

        return self.memories

    def clear(self):

        self.memories.clear()

    def search(self, keyword):

        keyword = keyword.lower()

        return [

            memory

            for memory in self.memories

            if keyword in memory.content.lower()

            or keyword in memory.title.lower()

        ]