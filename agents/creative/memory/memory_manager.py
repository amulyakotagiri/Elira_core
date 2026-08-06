from memory.short_term_memory import ShortTermMemory
from memory.long_term_memory import LongTermMemory

from memory.retrieval import MemoryRetriever
from memory.ranking import MemoryRanker


class MemoryManager:
    """
    Main interface for ELIRA Memory.
    """

    def __init__(self):

        self.short = ShortTermMemory()

        self.long = LongTermMemory()

        self.retriever = MemoryRetriever()

        self.ranker = MemoryRanker()

    def add_short(self, memory):

        self.short.add(memory)

    def add_long(self, memory):

        self.long.add(memory)

    def retrieve(

        self,

        query,

        limit=10

    ):

        memories = self.retriever.retrieve(

            self.short,

            self.long,

            query

        )

        ranked = self.ranker.rank(

            memories,

            query

        )

        for memory in ranked:

            memory.access()

        return ranked[:limit]