from models.base_model import ModelProfile


class ModelRegistry:
    """Registry of models available to ELIRA."""

    def __init__(self):
        self._models: dict[str, ModelProfile] = {}

    def register(self, model: ModelProfile):
        """Register a model."""

        if model.id in self._models:
            raise ValueError(
                f"Model '{model.id}' is already registered."
            )

        self._models[model.id] = model

    def unregister(self, model_id: str):
        """Remove a model."""

        if model_id in self._models:
            del self._models[model_id]

    def get(self, model_id: str):
        """Get a model by ID."""

        return self._models.get(model_id)

    def exists(self, model_id: str) -> bool:
        """Check whether a model is registered."""

        return model_id in self._models

    def list_models(self) -> list[ModelProfile]:
        """Return all registered models."""

        return list(self._models.values())

    def find_by_capability(
        self,
        capability: str,
    ) -> list[ModelProfile]:
        """Return models capable of performing a task."""

        return [
            model
            for model in self._models.values()
            if model.supports(capability)
        ]

    def info(self) -> dict:
        """Return information about registered models."""

        return {
            "count": len(self._models),
            "models": [
                model.info()
                for model in self._models.values()
            ],
        }