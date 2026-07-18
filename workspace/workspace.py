from datetime import datetime

from workspace.workspace_state import WorkspaceState

class Workspace:
    """Represents an isolated execution environment in ELIRA."""

    def __init__(
    self,
    name: str,
    description: str = ""
):
        self.name = name
        self.description = description
        self.state = WorkspaceState.CREATED
        self.created_at = datetime.now()

        self.memory_manager = None
        self.tool_manager = None
        self.permission_manager = None
        self.agent_manager = None
        self.event_bus = None 

    def start(self):
            """Start the workspace."""

            if self.state == WorkspaceState.RUNNING:
                return
            self.state = WorkspaceState.LOADING

            # Future initialization goes here.

            self.state = WorkspaceState.RUNNING

    def pause(self):
                """Pause the workspace."""

                if self.state != WorkspaceState.RUNNING:
                    return

                self.state = WorkspaceState.PAUSED

    def resume(self):
                """Resume a paused workspace."""

                if self.state != WorkspaceState.PAUSED:
                    return

                self.state = WorkspaceState.RUNNING

    def archive(self):
                """Archive the workspace."""

                if self.state == WorkspaceState.ARCHIVED:
                    return

                self.state = WorkspaceState.ARCHIVED    

    def status(self):
                """Return the current workspace state."""
                return self.state
            
    def info(self):
                """Return information about the workspace."""
                return {
                    "name": self.name,
                    "description": self.description,
                    "state": self.state.value,
                    "created_at": self.created_at.isoformat(),
                }