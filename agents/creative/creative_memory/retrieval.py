from creative_memory.memory import Memory


class MemoryRetriever:
    """
    ELIRA hybrid candidate retrieval.

    Retrieves candidates using:
        - keyword matching
        - title matching
        - content matching
        - tag matching
        - metadata matching

    Governance/access filtering is handled by MemoryManager
    before final results are returned.
    """

    def __init__(self):
        pass

    # =========================================================
    # TOKENIZE QUERY
    # =========================================================

    @staticmethod
    def _query_words(query: str) -> set[str]:

        if not query:
            return set()

        return {
            word.lower().strip(
                ".,!?;:()[]{}\"'"
            )
            for word in query.split()
            if len(
                word.strip(
                    ".,!?;:()[]{}\"'"
                )
            ) > 2
        }

    # =========================================================
    # SEARCHABLE TEXT
    # =========================================================

    @staticmethod
    def _searchable_text(
        memory: Memory
    ) -> str:

        parts = [
            memory.category,
            memory.title,
            memory.content,
            " ".join(memory.tags),
        ]

        metadata = getattr(
            memory,
            "metadata",
            {}
        )

        if isinstance(metadata, dict):

            for key, value in metadata.items():

                parts.append(
                    str(key)
                )

                parts.append(
                    str(value)
                )

        return " ".join(
            parts
        ).lower()

    # =========================================================
    # KEYWORD SCORE
    # =========================================================

    def keyword_score(
        self,
        memory: Memory,
        query: str
    ) -> float:

        words = self._query_words(
            query
        )

        if not words:
            return 0.0

        title = (
            memory.title
            .lower()
        )

        content = (
            memory.content
            .lower()
        )

        tags = " ".join(
            memory.tags
        ).lower()

        category = (
            memory.category
            .lower()
        )

        metadata = getattr(
            memory,
            "metadata",
            {}
        )

        metadata_text = " ".join(
            f"{key} {value}"
            for key, value in metadata.items()
        ).lower()

        score = 0.0

        for word in words:

            if word in title:
                score += 4.0

            if word in content:
                score += 2.0

            if word in tags:
                score += 3.0

            if word in category:
                score += 2.0

            if word in metadata_text:
                score += 1.0

        # Normalize so keyword scores remain
        # reasonably comparable across memories.

        return min(
            1.0,
            score / max(
                1.0,
                len(words) * 4.0
            )
        )

    # =========================================================
    # RETRIEVE
    # =========================================================

    def retrieve(
        self,
        short_memory,
        long_memory,
        query,
        limit=None
    ):

        memories = []

        memories.extend(
            short_memory.all()
        )

        memories.extend(
            long_memory.all()
        )

        # Remove object duplicates.

        unique = {}

        for memory in memories:

            key = (
                memory.category,
                memory.title,
                getattr(
                    memory,
                    "scope",
                    "global"
                ),
                getattr(
                    memory,
                    "agent_id",
                    None
                ),
                getattr(
                    memory,
                    "owner_id",
                    None
                ),
                getattr(
                    memory,
                    "project_id",
                    None
                ),
            )

            unique[key] = memory

        candidates = []

        for memory in unique.values():

            score = self.keyword_score(
                memory,
                query
            )

            if score > 0:

                candidates.append(
                    (
                        memory,
                        score
                    )
                )

        candidates.sort(
            key=lambda item: item[1],
            reverse=True
        )

        if limit is not None:

            return [
                memory
                for memory, score
                in candidates[:limit]
            ]

        return [
            memory
            for memory, score
            in candidates
        ]

    # =========================================================
    # RETRIEVE WITH SCORES
    # =========================================================

    def retrieve_scored(
        self,
        short_memory,
        long_memory,
        query,
        limit=None
    ):

        memories = []

        memories.extend(
            short_memory.all()
        )

        memories.extend(
            long_memory.all()
        )

        unique = {}

        for memory in memories:

            key = (
                memory.category,
                memory.title,
                getattr(
                    memory,
                    "scope",
                    "global"
                ),
                getattr(
                    memory,
                    "agent_id",
                    None
                ),
                getattr(
                    memory,
                    "owner_id",
                    None
                ),
                getattr(
                    memory,
                    "project_id",
                    None
                ),
            )

            unique[key] = memory

        results = []

        for memory in unique.values():

            score = self.keyword_score(
                memory,
                query
            )

            if score > 0:

                results.append(
                    (
                        memory,
                        score
                    )
                )

        results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        if limit is not None:

            return results[:limit]

        return results