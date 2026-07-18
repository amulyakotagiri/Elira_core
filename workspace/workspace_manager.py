from workspace.workspace import Workspace
from workspace.workspace_state import WorkspaceState

class WorkspaceManager:
    """Manages all workspaces in ELIRA."""

    def __init__(self):
        self._workspaces = {}
        self._focused_workspace = None

    def create(
    self,
    name: str,
    description: str = "",
):
        """Create a new workspace."""

        if name in self._workspaces:
         raise ValueError(f"Workspace '{name}' already exists.")

        workspace = Workspace(name, description)

        self._workspaces[name] = workspace

        return workspace
    
    def get(self, name: str):
        """Get a workspace by name."""

        return self._workspaces.get(name)
    
    def list(self):
        """Return all workspaces."""

        return list(self._workspaces.values())
    
    def delete(self, name: str):
        """Delete a workspace."""

        if name not in self._workspaces:
          return

        if self._focused_workspace == self._workspaces[name]:
            self._focused_workspace = None

        del self._workspaces[name]

    def start(self, name: str):
        """Start a workspace."""

        workspace = self.get(name)

        if workspace:
            workspace.start()

    def pause(self, name: str):
        """Pause a workspace."""

        workspace = self.get(name)

        if workspace:
            workspace.pause()
    
    def resume(self, name: str):
        """Resume a workspace."""

        workspace = self.get(name)

        if workspace:
            workspace.resume()
            
    def archive(self, name: str):
        """Archive a workspace."""

        workspace = self.get(name)

        if workspace:
            workspace.archive()

    def focus(self, name: str):
        """Focus on a workspace."""

        workspace = self.get(name)

        if workspace is None:
         return

        self._focused_workspace = workspace

    def focused_workspace(self):
        """Return the currently focused workspace."""

        return self._focused_workspace

    def running_workspaces(self):
        """Return all running workspaces."""

        return [
            workspace
            for workspace in self._workspaces.values()
            if workspace.state == WorkspaceState.ACTIVE
        ]

    def workspace_info(self, name: str):
        """Return workspace information."""

        workspace = self.get(name)

        if workspace:
            return workspace.info()

        return None      

             