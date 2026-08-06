class MemoryRanker:
    """
    Scores memories by relevance.
    """

    def score(self, memory, query: str):

        score = memory.importance

        query = query.lower()

        if query in memory.title.lower():
            score += 5

        if query in memory.content.lower():
            score += 4

        for tag in memory.tags:

            if query == tag.lower():
                score += 6

        score += memory.access_count

        return score

    def rank(self, memories, query):

        return sorted(

            memories,

            key=lambda m: self.score(
                m,
                query
            ),

            reverse=True
        )