from tools.base.tool import Tool


class ToolManager:
    """Manages all tools available in ELIRA."""

    def __init__(self):
        self._tools = {}

    def register(self, tool: Tool):
        """Register a tool."""

        self._tools[tool.name] = tool

    def unregister(self, name: str):
        """Remove a tool."""

        if name in self._tools:
            del self._tools[name]

    def get(self, name: str):
        """Return a tool by name."""

        return self._tools.get(name)

    def list_tools(self):
        """Return all registered tools."""

        return list(self._tools.values())