class ModelProfile:
    """Describes an AI model available to ELIRA."""

    def __init__(
        self,
        id: str,
        name: str,
        provider: str,
        capabilities: list[str],
        context_window: int | None = None,
        local: bool = False,
    ):
        self.id = id
        self.name = name
        self.provider = provider
        self.capabilities = capabilities
        self.context_window = context_window
        self.local = local

    def supports(self, capability: str) -> bool:
        """Check whether this model supports a capability."""

        return capability in self.capabilities

    def info(self) -> dict:
        """Return model information."""

        return {
            "id": self.id,
            "name": self.name,
            "provider": self.provider,
            "capabilities": self.capabilities,
            "context_window": self.context_window,
            "local": self.local,
        }