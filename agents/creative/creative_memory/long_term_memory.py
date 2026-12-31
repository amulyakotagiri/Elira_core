from creative_memory.memory import Memory


class LongTermMemory:
    """
    Persistent memory loaded from storage.
    """

    def __init__(self):

        self.memories = []

    def add(self, memory: Memory):

        self.memories.append(memory)

    def all(self):

        return self.memories

    def search(self, keyword):

        keyword = keyword.lower()

        return [

            memory

            for memory in self.memories

            if keyword in memory.content.lower()

            or keyword in memory.title.lower()

            or keyword in " ".join(memory.tags).lower()

        ]