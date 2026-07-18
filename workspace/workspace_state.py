from enum import Enum


class WorkspaceState(Enum):
    """Represents the lifecycle of a workspace."""

    CREATED = "CREATED"
    LOADING = "LOADING"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ARCHIVED = "ARCHIVED"
    ERROR = "ERROR"