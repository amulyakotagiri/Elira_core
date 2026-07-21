from enum import Enum


class ToolState(Enum):
    """Represents the lifecycle state of an ELIRA Tool."""

    CREATED = "CREATED"
    INITIALIZING = "INITIALIZING"
    READY = "READY"
    BUSY = "BUSY"
    DISABLED = "DISABLED"
    ERROR = "ERROR"