from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional


@dataclass
class Memory:
    """
    Represents one ELIRA memory item.

    Supports:
        - layered memory
        - scope isolation
        - confidence
        - provenance
        - expiration
        - decay
        - lifecycle status
        - versioning

    SQLite compatibility:
        Datetime values loaded from SQLite may arrive as
        ISO-format strings. This class normalizes them to
        datetime objects.
    """

    # =========================================================
    # CORE MEMORY CONTENT
    # =========================================================

    category: str

    title: str

    content: str

    source: str = ""

    importance: int = 5

    tags: list[str] = field(
        default_factory=list
    )

    metadata: dict[str, Any] = field(
        default_factory=dict
    )

    # =========================================================
    # TIME / ACCESS INFORMATION
    # =========================================================

    created_at: datetime = field(
        default_factory=datetime.now
    )

    accessed_at: datetime = field(
        default_factory=datetime.now
    )

    access_count: int = 0

    # =========================================================
    # MEMORY SCOPE
    # =========================================================

    scope: str = "global"

    # =========================================================
    # OWNERSHIP / ISOLATION
    # =========================================================

    agent_id: Optional[str] = None

    owner_id: Optional[str] = None

    project_id: Optional[str] = None

    # =========================================================
    # MEMORY QUALITY
    # =========================================================

    confidence: float = 1.0

    # =========================================================
    # PROVENANCE
    # =========================================================

    provenance: dict[str, Any] = field(
        default_factory=dict
    )

    # =========================================================
    # MEMORY LIFECYCLE
    # =========================================================

    expires_at: Optional[datetime] = None

    decay_rate: float = 0.0

    # active / archived / expired / deleted

    status: str = "active"

    version: int = 1

    # =========================================================
    # POST INITIALIZATION
    # =========================================================

    def __post_init__(self):

        self.created_at = self._normalize_datetime(
            self.created_at
        )

        self.accessed_at = self._normalize_datetime(
            self.accessed_at
        )

        self.expires_at = self._normalize_datetime(
            self.expires_at
        )

    # =========================================================
    # DATETIME NORMALIZATION
    # =========================================================

    @staticmethod
    def _normalize_datetime(
        value
    ) -> Optional[datetime]:
        """
        Convert SQLite ISO datetime strings into
        Python datetime objects.

        None remains None.
        Existing datetime objects remain datetime objects.
        """

        if value is None:

            return None

        if isinstance(
            value,
            datetime
        ):

            return value

        if isinstance(
            value,
            str
        ):

            value = value.strip()

            if not value:

                return None

            try:

                return datetime.fromisoformat(
                    value
                )

            except ValueError:

                # Compatibility with older
                # SQLite timestamp formats.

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
    # ACCESS
    # =========================================================

    def access(self):

        self.access_count += 1

        self.accessed_at = datetime.now()

    # =========================================================
    # EXPIRATION
    # =========================================================

    def is_expired(
        self
    ) -> bool:

        if self.status == "expired":

            return True

        # -----------------------------------------------------
        # Normalize in case a database adapter or external
        # operation assigned a string after initialization.
        # -----------------------------------------------------

        self.expires_at = self._normalize_datetime(
            self.expires_at
        )

        if self.expires_at is None:

            return False

        if datetime.now() >= self.expires_at:

            self.status = "expired"

            return True

        return False

    # =========================================================
    # ACTIVE CHECK
    # =========================================================

    def is_active(
        self
    ) -> bool:

        if self.status != "active":

            return False

        if self.is_expired():

            return False

        return True

    # =========================================================
    # PROVENANCE HELPER
    # =========================================================

    def add_provenance(
        self,
        key: str,
        value: Any
    ) -> None:

        self.provenance[key] = value

    # =========================================================
    # METADATA HELPER
    # =========================================================

    def add_metadata(
        self,
        key: str,
        value: Any
    ) -> None:

        self.metadata[key] = value

    # =========================================================
    # SERIALIZATION
    # =========================================================

    def to_dict(
        self
    ) -> dict[str, Any]:

        return {

            "category":
                self.category,

            "title":
                self.title,

            "content":
                self.content,

            "source":
                self.source,

            "importance":
                self.importance,

            "tags":
                list(self.tags),

            "metadata":
                dict(self.metadata),

            "created_at":
                self.created_at.isoformat()
                if self.created_at
                else None,

            "accessed_at":
                self.accessed_at.isoformat()
                if self.accessed_at
                else None,

            "access_count":
                self.access_count,

            "scope":
                self.scope,

            "agent_id":
                self.agent_id,

            "owner_id":
                self.owner_id,

            "project_id":
                self.project_id,

            "confidence":
                self.confidence,

            "provenance":
                dict(self.provenance),

            "expires_at":
                self.expires_at.isoformat()
                if self.expires_at
                else None,

            "decay_rate":
                self.decay_rate,

            "status":
                self.status,

            "version":
                self.version,
        }