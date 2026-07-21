from datetime import datetime

from tools.base.tool_state import ToolState


class Tool:
    """Base class for all ELIRA tools."""

    def __init__(
        self,
        name: str,
        description: str = ""
    ):
        self.name = name
        self.description = description

        self.state = ToolState.CREATED
        self.created_at = datetime.now()

    def start(self):
        """Initialize the tool."""

        if self.state == ToolState.READY:
            return

        self.state = ToolState.INITIALIZING

        # Future initialization

        self.state = ToolState.READY

    def stop(self):
        """Disable the tool."""

        self.state = ToolState.DISABLED

    def execute(self, *args, **kwargs):
        """Execute a tool action."""

        if self.state != ToolState.READY:
            raise RuntimeError(
                f"{self.name} is not ready."
            )

        self.state = ToolState.BUSY

        # Future implementation

        self.state = ToolState.READY

    def status(self):
        """Return the current tool state."""

        return self.state

    def info(self):
        """Return tool information."""

        return {
            "name": self.name,
            "description": self.description,
            "state": self.state.value,
            "created_at": self.created_at.isoformat(),
        }