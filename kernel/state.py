from enum import Enum


class KernelState(Enum):
    """Represents the lifecycle states of the ELIRA Kernel."""

    STOPPED = "STOPPED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    ERROR = "ERROR"