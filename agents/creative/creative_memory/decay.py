from datetime import datetime
from creative_memory.memory import Memory


class MemoryDecay:
    """
    ELIRA memory lifecycle and decay engine.

    Responsibilities:

        - calculate memory age
        - calculate inactivity
        - apply importance decay
        - protect important memories
        - protect permanent memories
        - respect access frequency
        - respect explicit expiration
        - update memory lifecycle status
        - never physically delete memories

    SQLite remains the permanent source of truth.
    """

    def __init__(
        self,
        minimum_importance=1,
        maximum_importance=10,
        decay_days=30,
    ):

        self.minimum_importance = minimum_importance
        self.maximum_importance = maximum_importance
        self.decay_days = decay_days

    # =========================================================
    # NORMALIZE DATETIME
    # =========================================================

    @staticmethod
    def _normalize_datetime(value):

        if value is None:
            return None

        if isinstance(value, datetime):
            return value

        if isinstance(value, str):

            value = value.strip()

            if not value:
                return None

            try:
                return datetime.fromisoformat(
                    value
                )

            except ValueError:

                formats = [
                    "%Y-%m-%d %H:%M:%S",
                    "%Y-%m-%d %H:%M:%S.%f",
                ]

                for fmt in formats:

                    try:
                        return datetime.strptime(
                            value,
                            fmt
                        )

                    except ValueError:
                        continue

        return None

    # =========================================================
    # CALCULATE AGE
    # =========================================================

    def age_days(
        self,
        memory: Memory
    ):

        now = datetime.now()

        accessed_at = self._normalize_datetime(
            memory.accessed_at
        )

        if accessed_at is None:
            return 0.0

        age = (
            now - accessed_at
        ).total_seconds()

        return max(
            0.0,
            age / 86400.0
        )

    # =========================================================
    # PROTECTED MEMORY
    # =========================================================

    @staticmethod
    def is_protected(
        memory: Memory
    ) -> bool:

        protected_categories = {
            "chapter",
            "character",
            "world",
            "preference",
            "decision",
            "project",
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

        if category in protected_categories:
            return True

        tags = {
            str(tag).strip().lower()
            for tag in memory.tags
        }

        if "permanent" in tags:
            return True

        if "protected" in tags:
            return True

        return False

    # =========================================================
    # ACCESS PROTECTION
    # =========================================================

    @staticmethod
    def access_protection(
        memory: Memory
    ) -> float:

        try:
            access_count = max(
                0,
                int(memory.access_count)
            )

        except (
            TypeError,
            ValueError
        ):

            access_count = 0

        # Every five accesses provides protection,
        # capped at a maximum bonus.

        return min(
            access_count // 5,
            2
        )

    # =========================================================
    # CALCULATE DECAY AMOUNT
    # =========================================================

    def calculate_decay(
        self,
        memory: Memory
    ) -> float:
        """
        Calculate how much importance should decay.

        No decay occurs for protected memories.

        The configured decay_rate can be used as a
        per-period multiplier. If it is zero, a
        conservative default is used.
        """

        if self.is_protected(memory):
            return 0.0

        age = self.age_days(
            memory
        )

        if age <= 0:
            return 0.0

        if self.decay_days <= 0:
            return 0.0

        periods = (
            age / self.decay_days
        )

        decay_rate = memory.decay_rate

        try:
            decay_rate = float(
                decay_rate
            )

        except (
            TypeError,
            ValueError
        ):
            decay_rate = 0.0

        # Conservative default for memories
        # that do not specify a decay rate.

        if decay_rate <= 0:
            decay_rate = 0.10

        decay = (
            periods
            * decay_rate
        )

        # Prevent a single lifecycle pass
        # from removing the entire memory.

        return max(
            0.0,
            min(
                3.0,
                decay
            )
        )

    # =========================================================
    # CALCULATE IMPORTANCE
    # =========================================================

    def calculate_importance(
        self,
        memory: Memory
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

        # -----------------------------------------------------
        # Time-based decay
        # -----------------------------------------------------

        decay = self.calculate_decay(
            memory
        )

        importance -= decay

        # -----------------------------------------------------
        # Frequently accessed memories receive protection.
        # -----------------------------------------------------

        importance += (
            self.access_protection(
                memory
            )
        )

        # -----------------------------------------------------
        # Protected categories receive protection.
        # -----------------------------------------------------

        if self.is_protected(memory):
            importance += 1

        # -----------------------------------------------------
        # Permanent memories receive additional protection.
        # -----------------------------------------------------

        tags = {
            str(tag).strip().lower()
            for tag in memory.tags
        }

        if "permanent" in tags:
            importance += 2

        # -----------------------------------------------------
        # Clamp
        # -----------------------------------------------------

        importance = max(
            self.minimum_importance,
            min(
                self.maximum_importance,
                importance
            )
        )

        return int(
            round(
                importance
            )
        )

    # =========================================================
    # UPDATE ONE MEMORY
    # =========================================================

    def update(
        self,
        memory: Memory
    ):

        old_importance = memory.importance

        # -----------------------------------------------------
        # Check expiration first.
        # -----------------------------------------------------

        was_expired = memory.is_expired()

        if was_expired:

            return {
                "memory": memory,
                "old_importance": old_importance,
                "new_importance": old_importance,
                "changed": False,
                "expired": True,
                "decay": 0.0,
            }

        # -----------------------------------------------------
        # Calculate new importance.
        # -----------------------------------------------------

        new_importance = self.calculate_importance(
            memory
        )

        memory.importance = new_importance

        # -----------------------------------------------------
        # Store lifecycle metadata.
        # -----------------------------------------------------

        memory.metadata[
            "last_decay_update"
        ] = datetime.now().isoformat()

        memory.metadata[
            "memory_age_days"
        ] = round(
            self.age_days(
                memory
            ),
            4
        )

        memory.metadata[
            "decay_applied"
        ] = round(
            self.calculate_decay(
                memory
            ),
            4
        )

        # -----------------------------------------------------
        # Lifecycle state.
        # -----------------------------------------------------

        if memory.status != "deleted":

            memory.status = "active"

        return {
            "memory": memory,
            "old_importance": old_importance,
            "new_importance": new_importance,
            "changed": (
                old_importance
                != new_importance
            ),
            "expired": False,
            "decay": self.calculate_decay(
                memory
            ),
        }

    # =========================================================
    # UPDATE MANY MEMORIES
    # =========================================================

    def update_all(
        self,
        memories
    ):

        results = []

        for memory in memories:

            results.append(
                self.update(
                    memory
                )
            )

        return results