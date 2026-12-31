from creative_memory.memory_manager import MemoryManager


class MemoryContext:
    """
    ELIRA Context Construction Layer.

    Converts governed hybrid-retrieval results into a
    compact, relevant, agent-ready context.

    Responsibilities:

        - retrieve relevant memories
        - remove duplicates
        - filter weak results
        - preserve ordering
        - include importance/confidence
        - include scope/provenance
        - enforce context limits
        - construct prompt-ready context
    """

    def __init__(
        self,
        memory_manager=None
    ):

        self.memory_manager = (
            memory_manager
            or MemoryManager()
        )

    # =========================================================
    # RETRIEVE
    # =========================================================

    def retrieve(
        self,
        query,
        limit=5,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):

        return self.memory_manager.hybrid_retrieve(
            query,
            limit,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

    # =========================================================
    # DEDUPLICATE
    # =========================================================

    @staticmethod
    def _deduplicate(
        results
    ):

        seen = set()
        unique = []

        for memory, score in results:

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

            if key in seen:
                continue

            seen.add(key)

            unique.append(
                (
                    memory,
                    score
                )
            )

        return unique

    # =========================================================
    # FILTER
    # =========================================================

    @staticmethod
    def _filter_results(
        results,
        minimum_score=0.0
    ):

        filtered = []

        for memory, score in results:

            try:
                score = float(score)
            except (
                TypeError,
                ValueError
            ):
                continue

            if score < minimum_score:
                continue

            if hasattr(
                memory,
                "is_active"
            ):

                try:

                    if not memory.is_active():
                        continue

                except Exception:
                    pass

            filtered.append(
                (
                    memory,
                    score
                )
            )

        return filtered

    # =========================================================
    # BUILD CONTEXT
    # =========================================================

    def build_context(
        self,
        query,
        limit=5,
        *,
        max_characters=12000,
        minimum_score=0.0,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        Build bounded agent-ready memory context.
        """

        results = self.retrieve(
            query,
            limit,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

        if not results:

            return "No relevant memory was found."

        # -----------------------------------------------------
        # Remove duplicate memories.
        # -----------------------------------------------------

        results = self._deduplicate(
            results
        )

        # -----------------------------------------------------
        # Remove invalid/weak/expired memories.
        # -----------------------------------------------------

        results = self._filter_results(
            results,
            minimum_score=minimum_score
        )

        if not results:

            return "No relevant memory was found."

        # -----------------------------------------------------
        # Build context.
        # -----------------------------------------------------

        lines = []

        character_count = 0

        for index, item in enumerate(
            results,
            start=1
        ):

            memory = item[0]
            score = item[1]

            confidence = getattr(
                memory,
                "confidence",
                1.0
            )

            scope = getattr(
                memory,
                "scope",
                "global"
            )

            provenance = getattr(
                memory,
                "provenance",
                {}
            )

            if not isinstance(
                provenance,
                dict
            ):
                provenance = {}

            block = []

            block.append(
                f"[Memory {index}]"
            )

            block.append(
                f"Category: {memory.category}"
            )

            block.append(
                f"Title: {memory.title}"
            )

            block.append(
                f"Importance: {memory.importance}"
            )

            block.append(
                f"Confidence: {float(confidence):.2f}"
            )

            block.append(
                f"Relevance: {float(score):.3f}"
            )

            block.append(
                f"Scope: {scope}"
            )

            if provenance:

                source = (
                    provenance.get(
                        "source"
                    )
                    or
                    provenance.get(
                        "consolidated_from"
                    )
                )

                if source:

                    block.append(
                        f"Provenance: {source}"
                    )

            block.append(
                f"Content: {memory.content}"
            )

            block.append("")

            text = "\n".join(
                block
            )

            # -------------------------------------------------
            # Context-size protection.
            # -------------------------------------------------

            if (
                character_count
                +
                len(text)
                >
                max_characters
            ):
                break

            lines.append(
                text
            )

            character_count += len(
                text
            )

        if not lines:

            return "No relevant memory was found."

        return "\n".join(
            lines
        ).strip()

    # =========================================================
    # STRUCTURED CONTEXT
    # =========================================================

    def structured_context(
        self,
        query,
        limit=5,
        *,
        minimum_score=0.0,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):

        results = self.retrieve(
            query,
            limit,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

        results = self._deduplicate(
            results
        )

        results = self._filter_results(
            results,
            minimum_score=minimum_score
        )

        structured = []

        for memory, score in results:

            structured.append({

                "category": memory.category,

                "title": memory.title,

                "content": memory.content,

                "importance": memory.importance,

                "confidence": getattr(
                    memory,
                    "confidence",
                    1.0
                ),

                "relevance": float(
                    score
                ),

                "scope": getattr(
                    memory,
                    "scope",
                    "global"
                ),

                "agent_id": getattr(
                    memory,
                    "agent_id",
                    None
                ),

                "owner_id": getattr(
                    memory,
                    "owner_id",
                    None
                ),

                "project_id": getattr(
                    memory,
                    "project_id",
                    None
                ),

                "provenance": getattr(
                    memory,
                    "provenance",
                    {}
                ),
            })

        return structured

    # =========================================================
    # PROMPT SECTION
    # =========================================================

    def prompt_section(
        self,
        query,
        limit=5,
        *,
        max_characters=12000,
        minimum_score=0.0,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):

        context = self.build_context(
            query,
            limit,
            max_characters=max_characters,
            minimum_score=minimum_score,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

        return (
            "RELEVANT ELIRA MEMORY\n"
            "======================\n"
            f"{context}\n"
            "======================"
        )
