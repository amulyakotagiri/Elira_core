from datetime import datetime, timezone


class MemoryRanker:
    """
    ELIRA memory reranker.

    Combines:

        semantic relevance
        keyword relevance
        importance
        confidence
        recency
        access frequency
        provenance
        memory scope
    """

    # =========================================================
    # NORMALIZE
    # =========================================================

    @staticmethod
    def _clamp(
        value,
        minimum=0.0,
        maximum=1.0
    ):

        return max(
            minimum,
            min(
                maximum,
                value
            )
        )

    # =========================================================
    # IMPORTANCE SCORE
    # =========================================================

    @staticmethod
    def importance_score(
        memory
    ):

        try:

            importance = float(
                memory.importance
            )

        except (
            TypeError,
            ValueError
        ):

            importance = 5.0

        return MemoryRanker._clamp(
            importance / 10.0
        )

    # =========================================================
    # CONFIDENCE SCORE
    # =========================================================

    @staticmethod
    def confidence_score(
        memory
    ):

        try:

            confidence = float(
                getattr(
                    memory,
                    "confidence",
                    1.0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            confidence = 1.0

        return MemoryRanker._clamp(
            confidence
        )

    # =========================================================
    # RECENCY SCORE
    # =========================================================

    @staticmethod
    def recency_score(
        memory
    ):

        accessed_at = getattr(
            memory,
            "accessed_at",
            None
        )

        if accessed_at is None:
            return 0.0

        if isinstance(
            accessed_at,
            str
        ):

            try:

                accessed_at = (
                    datetime.fromisoformat(
                        accessed_at
                    )
                )

            except ValueError:

                return 0.0

        from datetime import timezone

        age_days = max(
            0.0,
            (
                datetime.now(timezone.utc)
                -
                (
                    accessed_at
                    if accessed_at.tzinfo is not None
                    else accessed_at.replace(tzinfo=timezone.utc)
                )
            ).total_seconds()
            / 86400.0
        )

        # Full score for recent memories,
        # gradually decreasing over 30 days.

        return MemoryRanker._clamp(
            1.0
            -
            (
                age_days
                /
                30.0
            )
        )

    # =========================================================
    # ACCESS SCORE
    # =========================================================

    @staticmethod
    def access_score(
        memory
    ):

        try:

            count = max(
                0,
                int(
                    memory.access_count
                )
            )

        except (
            TypeError,
            ValueError
        ):

            count = 0

        return MemoryRanker._clamp(
            count / 20.0
        )

    # =========================================================
    # PROVENANCE SCORE
    # =========================================================

    @staticmethod
    def provenance_score(
        memory
    ):

        provenance = getattr(
            memory,
            "provenance",
            {}
        )

        if not provenance:
            return 0.5

        return MemoryRanker._clamp(
            0.5
            +
            (
                min(
                    len(provenance),
                    5
                )
                * 0.1
            )
        )

    # =========================================================
    # SCOPE SCORE
    # =========================================================

    @staticmethod
    def scope_score(
        memory
    ):

        scope = str(
            getattr(
                memory,
                "scope",
                "global"
            )
        ).lower()

        # Scope should not dominate relevance.
        # It provides only a small reranking signal.

        if scope == "session":
            return 0.70

        if scope == "private":
            return 0.85

        if scope == "project":
            return 0.90

        return 0.80

    # =========================================================
    # SCORE
    # =========================================================

    def score(
        self,
        memory,
        query: str,
        *,
        semantic_score=0.0,
        keyword_score=0.0
    ):

        semantic_score = self._clamp(
            semantic_score
        )

        keyword_score = self._clamp(
            keyword_score
        )

        importance = (
            self.importance_score(
                memory
            )
        )

        confidence = (
            self.confidence_score(
                memory
            )
        )

        recency = (
            self.recency_score(
                memory
            )
        )

        access = (
            self.access_score(
                memory
            )
        )

        provenance = (
            self.provenance_score(
                memory
            )
        )

        scope = (
            self.scope_score(
                memory
            )
        )

        # -----------------------------------------------------
        # Weighted hybrid reranking.
        # -----------------------------------------------------

        final_score = (

            semantic_score * 0.35

            +

            keyword_score * 0.20

            +

            importance * 0.15

            +

            confidence * 0.10

            +

            recency * 0.08

            +

            access * 0.05

            +

            provenance * 0.04

            +

            scope * 0.03
        )

        return round(
            final_score,
            6
        )

    # =========================================================
    # RANK
    # =========================================================

    def rank(
        self,
        memories,
        query: str
    ):

        ranked = []

        for memory in memories:

            score = self.score(
                memory,
                query
            )

            ranked.append(
                (
                    memory,
                    score
                )
            )

        ranked.sort(
            key=lambda item: item[1],
            reverse=True
        )

        return [
            memory
            for memory, score
            in ranked
        ]

    # =========================================================
    # RERANK HYBRID RESULTS
    # =========================================================

    def rerank(
        self,
        candidates,
        query: str,
        limit=None
    ):

        results = []

        for candidate in candidates:

            memory = candidate[
                "memory"
            ]

            semantic_score = candidate.get(
                "semantic_score",
                0.0
            )

            keyword_score = candidate.get(
                "keyword_score",
                0.0
            )

            final_score = self.score(
                memory,
                query,
                semantic_score=semantic_score,
                keyword_score=keyword_score
            )

            results.append(
                (
                    memory,
                    final_score
                )
            )

        results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        if limit is not None:

            return results[:limit]

        return results

