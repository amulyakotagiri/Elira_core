from enum import Enum


class AgentState(Enum):
    """Represents the lifecycle state of an ELIRA Agent."""

    CREATED = "CREATED"
    STARTING = "STARTING"
    IDLE = "IDLE"
    BUSY = "BUSY"
    PAUSED = "PAUSED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    ERROR = "ERROR"