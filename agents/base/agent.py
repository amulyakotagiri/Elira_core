from datetime import datetime

from agents.base.agent_state import AgentState


class Agent:
    """Base class for all ELIRA AI agents."""

    def __init__(
        self,
        id: str,
        name: str,
        description: str,
        kernel,
        workspace=None,
    ):
        self.id = id
        self.name = name
        self.description = description

        self.kernel = kernel
        self.workspace = workspace

        self.state = AgentState.CREATED
        self.created_at = datetime.now()

    def start(self):
        """Start the agent."""

        if self.state == AgentState.IDLE:
            return

        self.state = AgentState.STARTING

        # Future initialization

        self.state = AgentState.IDLE

    def stop(self):
        """Stop the agent."""

        if self.state == AgentState.STOPPED:
            return

        self.state = AgentState.STOPPING

        # Future cleanup

        self.state = AgentState.STOPPED

    def pause(self):
        """Pause the agent."""

        if self.state != AgentState.BUSY:
            return

        self.state = AgentState.PAUSED

    def resume(self):
        """Resume the agent."""

        if self.state != AgentState.PAUSED:
            return

        self.state = AgentState.BUSY

    def execute(self, task):
        """Execute a task."""

        self.state = AgentState.BUSY

        # Implemented in subclasses

        self.state = AgentState.IDLE

    def status(self):
        """Return the current state."""

        return self.state

    def info(self):
        """Return information about the agent."""

        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "workspace": (
                self.workspace.name
                if self.workspace
                else None
            ),
            "state": self.state.value,
            "created_at": self.created_at.isoformat(),
        }