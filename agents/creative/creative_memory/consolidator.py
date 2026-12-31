from creative_memory.memory import Memory


class MemoryConsolidator:
    """
    ELIRA long-term memory consolidation engine.

    Responsibilities:

        - inspect short-term memories
        - apply governance rules
        - calculate importance
        - detect duplicates
        - select preferred memories
        - promote important memories
        - preserve memory scope
        - preserve provenance
        - avoid promoting expired/deleted memories
        - keep SQLite as the persistent source of truth
    """

    def __init__(
        self,
        memory_manager
    ):

        self.memory_manager = memory_manager

        self.governance = (
            memory_manager.governance
        )

    # =========================================================
    # SHOULD CONSOLIDATE
    # =========================================================

    def should_consolidate(
        self,
        memory: Memory
    ) -> bool:
        """
        Determine whether a memory is valuable enough
        for long-term persistence.
        """

        # -----------------------------------------------------
        # Never consolidate deleted or expired memories.
        # -----------------------------------------------------

        if memory.status == "deleted":
            return False

        if memory.is_expired():
            return False

        # -----------------------------------------------------
        # Apply governance normalization.
        # -----------------------------------------------------

        self.governance.prepare(
            memory
        )

        # -----------------------------------------------------
        # Explicit permanent tag.
        # -----------------------------------------------------

        tags = {
            str(tag).strip().lower()
            for tag in memory.tags
        }

        if "permanent" in tags:
            return True

        # -----------------------------------------------------
        # Explicit long-term tag.
        # -----------------------------------------------------

        if "long-term" in tags:
            return True

        # -----------------------------------------------------
        # Important memory score.
        # -----------------------------------------------------

        importance_score = (
            self.governance.calculate_importance_score(
                memory
            )
        )

        if (
            memory.importance >= 7
            or
            importance_score >= 7.0
        ):
            return True

        # -----------------------------------------------------
        # Important categories.
        # -----------------------------------------------------

        important_categories = {
            "preference",
            "decision",
            "project",
            "character",
            "chapter",
            "world",
            "rule",
            "goal",
            "fact",
            "continuity",
        }

        category = (
            memory.category
            .strip()
            .lower()
        )

        if category in important_categories:
            return True

        return False

    # =========================================================
    # PREPARE MEMORY
    # =========================================================

    def prepare_memory(
        self,
        memory: Memory
    ) -> Memory:

        self.governance.prepare(
            memory
        )

        # Store consolidation metadata.

        memory.metadata[
            "consolidation_candidate"
        ] = True

        return memory

    # =========================================================
    # CONSOLIDATE ONE MEMORY
    # =========================================================

    def consolidate(
        self,
        memory: Memory
    ):

        memory = self.prepare_memory(
            memory
        )

        # -----------------------------------------------------
        # Check whether memory should be promoted.
        # -----------------------------------------------------

        if not self.should_consolidate(
            memory
        ):

            return {
                "saved": False,
                "memory": memory,
                "reason": (
                    "Memory not important enough."
                ),
            }

        # -----------------------------------------------------
        # Validate memory before persistence.
        # -----------------------------------------------------

        valid, errors = (
            self.governance.validate(
                memory
            )
        )

        if not valid:

            return {
                "saved": False,
                "memory": memory,
                "reason": (
                    "Memory validation failed: "
                    +
                    "; ".join(errors)
                ),
            }

        # -----------------------------------------------------
        # Check for duplicates already in long-term memory.
        # -----------------------------------------------------

        existing_memories = []

        try:

            existing_memories = (
                self.memory_manager.database.all()
            )

        except Exception:

            existing_memories = []

        key = (
            self.governance.duplicate_key(
                memory
            )
        )

        duplicates = [
            existing
            for existing in existing_memories
            if (
                self.governance.duplicate_key(
                    existing
                )
                == key
            )
        ]

        # -----------------------------------------------------
        # If duplicate exists, keep preferred memory.
        # -----------------------------------------------------

        if duplicates:

            preferred = memory

            for existing in duplicates:

                preferred = (
                    self.governance.choose_preferred(
                        preferred,
                        existing
                    )
                )

            # If existing memory is preferred,
            # don't create another copy.

            if preferred is not memory:

                return {
                    "saved": False,
                    "duplicate": True,
                    "memory": preferred,
                    "reason": (
                        "Duplicate detected; "
                        "existing preferred memory retained."
                    ),
                }

            # New memory is better than existing duplicate.

            memory.version = (
                max(
                    existing.version
                    for existing in duplicates
                )
                + 1
            )

            memory.metadata[
                "replaced_duplicate"
            ] = True

        # -----------------------------------------------------
        # Preserve provenance.
        # -----------------------------------------------------

        memory.provenance.setdefault(
            "consolidated_from",
            "short_term_memory"
        )

        # -----------------------------------------------------
        # Persist through MemoryManager.
        # -----------------------------------------------------

        saved = (
            self.memory_manager.add_long(
                memory
            )
        )

        return {
            "saved": True,
            "duplicate": bool(duplicates),
            "memory": saved,
            "reason": (
                "Memory consolidated into "
                "long-term storage."
            ),
        }

    # =========================================================
    # CONSOLIDATE SHORT-TERM MEMORY
    # =========================================================

    def consolidate_short_term(
        self
    ):

        results = []

        memories = list(
            self.memory_manager.short.all()
        )

        for memory in memories:

            result = (
                self.consolidate(
                    memory
                )
            )

            results.append(
                result
            )

        return results

    # =========================================================
    # CONSOLIDATE WORKING MEMORY
    # =========================================================

    def consolidate_working_memory(
        self
    ):

        results = []

        memories = list(
            self.memory_manager.working.all()
        )

        for memory in memories:

            result = (
                self.consolidate(
                    memory
                )
            )

            results.append(
                result
            )

        return results

    # =========================================================
    # CONSOLIDATE ALL TEMPORARY MEMORY
    # =========================================================

    def consolidate_all(
        self
    ):

        results = []

        results.extend(
            self.consolidate_short_term()
        )

        results.extend(
            self.consolidate_working_memory()
        )

        return results

    # =========================================================
    # CONSOLIDATE AND CLEAR SHORT-TERM
    # =========================================================

    def consolidate_and_clear(
        self
    ):

        results = (
            self.consolidate_short_term()
        )

        self.memory_manager.short.clear()

        return results

    # =========================================================
    # SUMMARY
    # =========================================================

    @staticmethod
    def summarize_results(
        results
    ):

        saved = sum(
            1
            for result in results
            if result.get("saved")
        )

        duplicates = sum(
            1
            for result in results
            if result.get("duplicate")
        )

        skipped = (
            len(results)
            -
            saved
        )

        return {
            "total": len(results),
            "saved": saved,
            "duplicates": duplicates,
            "skipped": skipped,
        }