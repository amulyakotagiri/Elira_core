from datetime import datetime

from agents.base.agent_state import AgentState


class Agent:
    """Base class for all ELIRA Agents."""

    def __init__(
        self,
        name: str,
        role: str,
        workspace=None
    ):
        self.name = name
        self.role = role
        self.workspace = workspace

        self.state = AgentState.CREATED
        self.created_at = datetime.now()

        # These will be connected later
        self.memory = None
        self.tools = None
        self.permissions = None
        self.knowledge = None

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

        # Task execution will be implemented later

        self.state = AgentState.IDLE

    def status(self):
        """Return the current state."""

        return self.state

    def info(self):
        """Return information about this agent."""

        return {
            "name": self.name,
            "role": self.role,
            "workspace": (
                self.workspace.name
                if self.workspace else None
            ),
            "state": self.state.value,
            "created_at": self.created_at.isoformat(),
        }