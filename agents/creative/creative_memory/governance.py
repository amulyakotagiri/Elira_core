from datetime import datetime
from typing import Optional
import math

from creative_memory.memory import Memory
from creative_memory.scope import MemoryScope, can_access


class MemoryGovernance:
    """
    Central governance layer for ELIRA memory.

    Responsibilities:

        - permission checking
        - scope enforcement
        - ownership validation
        - project isolation
        - lifecycle validation
        - expiration handling
        - importance scoring
        - confidence normalization
        - deduplication decisions
    """

    # =========================================================
    # INITIALIZATION
    # =========================================================

    def __init__(
        self,
        minimum_confidence: float = 0.0,
        maximum_confidence: float = 1.0,
    ):

        self.minimum_confidence = minimum_confidence
        self.maximum_confidence = maximum_confidence

    # =========================================================
    # ACCESS CONTROL
    # =========================================================

    def can_access(
        self,
        memory: Memory,
        *,
        agent_id: Optional[str] = None,
        owner_id: Optional[str] = None,
        project_id: Optional[str] = None,
    ) -> bool:

        if memory.status == "deleted":
            return False

        if memory.is_expired():
            return False

        return can_access(
            memory.scope,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id,
            memory_agent_id=memory.agent_id,
            memory_owner_id=memory.owner_id,
            memory_project_id=memory.project_id,
        )

    # =========================================================
    # FILTER ACCESSIBLE MEMORIES
    # =========================================================

    def filter_accessible(
        self,
        memories: list[Memory],
        *,
        agent_id: Optional[str] = None,
        owner_id: Optional[str] = None,
        project_id: Optional[str] = None,
    ) -> list[Memory]:

        results = []

        for memory in memories:

            if self.can_access(
                memory,
                agent_id=agent_id,
                owner_id=owner_id,
                project_id=project_id,
            ):
                results.append(memory)

        return results

    # =========================================================
    # IMPORTANCE NORMALIZATION
    # =========================================================

    @staticmethod
    def normalize_importance(
        importance
    ) -> int:

        try:
            value = int(importance)

        except (TypeError, ValueError):
            value = 5

        return max(
            1,
            min(
                10,
                value
            )
        )

    # =========================================================
    # CONFIDENCE NORMALIZATION
    # =========================================================

    def normalize_confidence(
        self,
        confidence
    ) -> float:

        try:
            value = float(confidence)

        except (TypeError, ValueError):
            value = 1.0

        return max(
            self.minimum_confidence,
            min(
                self.maximum_confidence,
                value
            )
        )

    # =========================================================
    # RECENCY SCORE
    # =========================================================

    @staticmethod
    def recency_score(
        memory: Memory,
        now: Optional[datetime] = None
    ) -> float:

        if now is None:
            now = datetime.now()

        accessed_at = memory.accessed_at

        if isinstance(accessed_at, str):
            accessed_at = Memory._normalize_datetime(
                accessed_at
            )

        if accessed_at is None:
            return 0.0

        age_seconds = (
            now - accessed_at
        ).total_seconds()

        if age_seconds <= 0:
            return 1.0

        week_seconds = 7 * 24 * 60 * 60

        score = 1.0 - (
            age_seconds / week_seconds
        )

        return max(
            0.0,
            min(
                1.0,
                score
            )
        )

    # =========================================================
    # ACCESS FREQUENCY SCORE
    # =========================================================

    @staticmethod
    def access_frequency_score(
        memory: Memory
    ) -> float:

        try:
            count = max(
                0,
                int(memory.access_count)
            )

        except (TypeError, ValueError):
            count = 0

        if count == 0:
            return 0.0

        score = (
            math.log10(count + 1)
            /
            math.log10(101)
        )

        return max(
            0.0,
            min(
                1.0,
                score
            )
        )

    # =========================================================
    # PROVENANCE SCORE
    # =========================================================

    @staticmethod
    def provenance_score(
        memory: Memory
    ) -> float:

        provenance = memory.provenance

        if not provenance:
            return 0.5

        score = 0.5

        trusted_keys = {
            "source",
            "model",
            "agent",
            "tool",
            "document",
            "chapter",
            "test",
        }

        matched = (
            trusted_keys
            &
            set(provenance.keys())
        )

        if matched:
            score += (
                0.1
                *
                min(
                    len(matched),
                    5
                )
            )

        return max(
            0.0,
            min(
                1.0,
                score
            )
        )

    # =========================================================
    # MEMORY TYPE SCORE
    # =========================================================

    @staticmethod
    def memory_type_score(
        memory: Memory
    ) -> float:

        category = (
            memory.category
            .strip()
            .lower()
        )

        high_value = {
            "fact",
            "chapter",
            "character",
            "world",
            "plot",
            "continuity",
            "decision",
            "constraint",
            "rule",
            "project",
        }

        temporary = {
            "temporary",
            "session",
            "scratch",
            "debug",
            "test",
        }

        if category in high_value:
            return 1.0

        if category in temporary:
            return 0.25

        return 0.6

    # =========================================================
    # IMPORTANCE SCORE
    # =========================================================

    def calculate_importance_score(
        self,
        memory: Memory,
        *,
        now: Optional[datetime] = None,
    ) -> float:

        if now is None:
            now = datetime.now()

        base = (
            self.normalize_importance(
                memory.importance
            )
            / 10.0
        )

        confidence = (
            self.normalize_confidence(
                memory.confidence
            )
        )

        recency = (
            self.recency_score(
                memory,
                now
            )
        )

        frequency = (
            self.access_frequency_score(
                memory
            )
        )

        provenance = (
            self.provenance_score(
                memory
            )
        )

        memory_type = (
            self.memory_type_score(
                memory
            )
        )

        score = (
            base * 0.40
            +
            confidence * 0.20
            +
            recency * 0.15
            +
            frequency * 0.10
            +
            provenance * 0.05
            +
            memory_type * 0.10
        )

        return round(
            max(
                0.0,
                min(
                    10.0,
                    score * 10.0
                )
            ),
            4
        )

    # =========================================================
    # APPLY IMPORTANCE SCORE
    # =========================================================

    def apply_importance_score(
        self,
        memory: Memory,
        *,
        now: Optional[datetime] = None,
    ) -> Memory:

        if "base_importance" not in memory.metadata:

            memory.metadata[
                "base_importance"
            ] = self.normalize_importance(
                memory.importance
            )

        score = (
            self.calculate_importance_score(
                memory,
                now=now
            )
        )

        memory.metadata[
            "importance_score"
        ] = score

        memory.metadata[
            "importance_updated_at"
        ] = datetime.now().isoformat()

        return memory

    # =========================================================
    # PREPARE MEMORY
    # =========================================================

    def prepare(
        self,
        memory: Memory
    ) -> Memory:

        memory.importance = (
            self.normalize_importance(
                memory.importance
            )
        )

        memory.confidence = (
            self.normalize_confidence(
                memory.confidence
            )
        )

        if not memory.scope:
            memory.scope = (
                MemoryScope.GLOBAL.value
            )

        if memory.status not in {
            "active",
            "archived",
            "expired",
            "deleted",
        }:
            memory.status = "active"

        if memory.decay_rate < 0:
            memory.decay_rate = 0.0

        if memory.version < 1:
            memory.version = 1

        self.apply_importance_score(
            memory
        )

        return memory

    # =========================================================
    # LIFECYCLE
    # =========================================================

    def update_lifecycle(
        self,
        memory: Memory
    ) -> Memory:

        if memory.status == "deleted":
            return memory

        if memory.is_expired():
            memory.status = "expired"

        return memory

    # =========================================================
    # ACTIVE / USABLE MEMORY
    # =========================================================

    def is_usable(
        self,
        memory: Memory
    ) -> bool:

        self.update_lifecycle(
            memory
        )

        return (
            memory.status == "active"
            and
            not memory.is_expired()
        )

    # =========================================================
    # SCOPE-AWARE DEDUPLICATION KEY
    # =========================================================

    @staticmethod
    def duplicate_key(
        memory: Memory
    ):
        """
        Create a scope-aware deduplication key.

        GLOBAL:
            category + title + scope

        PROJECT:
            category + title + scope + project_id

        PRIVATE:
            category + title + scope +
            agent_id + owner_id + project_id

        SESSION:
            category + title + scope +
            agent_id + owner_id
        """

        category = (
            memory.category
            .strip()
            .lower()
        )

        title = (
            memory.title
            .strip()
            .lower()
        )

        scope = (
            memory.scope
            .strip()
            .lower()
        )

        agent_id = (
            memory.agent_id
            or ""
        ).strip().lower()

        owner_id = (
            memory.owner_id
            or ""
        ).strip().lower()

        project_id = (
            memory.project_id
            or ""
        ).strip().lower()

        # -----------------------------------------------------
        # PRIVATE
        # -----------------------------------------------------

        if scope == "private":

            return (
                category,
                title,
                scope,
                agent_id,
                owner_id,
                project_id,
            )

        # -----------------------------------------------------
        # PROJECT
        # -----------------------------------------------------

        if scope == "project":

            return (
                category,
                title,
                scope,
                project_id,
            )

        # -----------------------------------------------------
        # SESSION
        # -----------------------------------------------------

        if scope == "session":

            return (
                category,
                title,
                scope,
                agent_id,
                owner_id,
            )

        # -----------------------------------------------------
        # GLOBAL
        # -----------------------------------------------------

        return (
            category,
            title,
            scope,
        )

    # =========================================================
    # FIND DUPLICATES
    # =========================================================

    def find_duplicates(
        self,
        memories: list[Memory]
    ) -> list[tuple[Memory, Memory]]:

        seen = {}

        duplicates = []

        for memory in memories:

            key = self.duplicate_key(
                memory
            )

            if key in seen:

                duplicates.append(
                    (
                        seen[key],
                        memory
                    )
                )

            else:

                seen[key] = memory

        return duplicates

    # =========================================================
    # SELECT PREFERRED MEMORY
    # =========================================================

    def choose_preferred(
        self,
        first: Memory,
        second: Memory
    ) -> Memory:

        first_score = (
            int(
                first.status == "active"
            ),
            self.calculate_importance_score(
                first
            ),
            first.confidence,
            first.access_count,
            first.version,
        )

        second_score = (
            int(
                second.status == "active"
            ),
            self.calculate_importance_score(
                second
            ),
            second.confidence,
            second.access_count,
            second.version,
        )

        if second_score > first_score:
            return second

        return first

    # =========================================================
    # VALIDATE MEMORY
    # =========================================================

    def validate(
        self,
        memory: Memory
    ) -> tuple[bool, list[str]]:

        errors = []

        if not memory.category.strip():
            errors.append(
                "category is required"
            )

        if not memory.title.strip():
            errors.append(
                "title is required"
            )

        if not memory.content.strip():
            errors.append(
                "content is required"
            )

        if memory.scope not in {
            MemoryScope.PRIVATE.value,
            MemoryScope.PROJECT.value,
            MemoryScope.GLOBAL.value,
            MemoryScope.SESSION.value,
        }:

            errors.append(
                f"invalid scope: {memory.scope}"
            )

        if not (
            0.0
            <= memory.confidence
            <= 1.0
        ):

            errors.append(
                "confidence must be between 0.0 and 1.0"
            )

        if (
            memory.importance < 1
            or
            memory.importance > 10
        ):

            errors.append(
                "importance must be between 1 and 10"
            )

        if memory.decay_rate < 0:

            errors.append(
                "decay_rate cannot be negative"
            )

        # -----------------------------------------------------
        # PRIVATE MEMORY REQUIREMENTS
        # -----------------------------------------------------

        if memory.scope == "private":

            if not (
                memory.owner_id
                or memory.agent_id
            ):

                errors.append(
                    "private memory requires owner_id or agent_id"
                )

        # -----------------------------------------------------
        # PROJECT MEMORY REQUIREMENTS
        # -----------------------------------------------------

        if memory.scope == "project":

            if not memory.project_id:

                errors.append(
                    "project memory requires project_id"
                )

        return (
            len(errors) == 0,
            errors
        )

    # =========================================================
    # GOVERN MEMORY
    # =========================================================

    def govern(
        self,
        memory: Memory
    ) -> Memory:

        memory = self.prepare(
            memory
        )

        valid, errors = self.validate(
            memory
        )

        if not valid:

            raise ValueError(
                "Invalid memory: "
                +
                "; ".join(
                    errors
                )
            )

        return memory