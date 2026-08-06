from typing import Dict, List, Optional

from ai.models.model import AIModel
from ai.capabilities.capability import Capability


class ModelRegistry:
    """
    Stores and manages all available AI models.
    """

    def __init__(self):
        self._models: Dict[str, AIModel] = {}

    def register(self, model: AIModel) -> None:
        """
        Register a new AI model.
        """
        self._models[model.name] = model

    def unregister(self, model_name: str) -> None:
        """
        Remove a model from the registry.
        """
        self._models.pop(model_name, None)

    def get(self, model_name: str) -> Optional[AIModel]:
        """
        Get a model by name.
        """
        return self._models.get(model_name)

    def list_models(self) -> List[AIModel]:
        """
        Return every registered model.
        """
        return list(self._models.values())

    def models_for_capability(
        self,
        capability: Capability
    ) -> List[AIModel]:
        """
        Return every model supporting a capability.
        """
        return [
            model
            for model in self._models.values()
            if capability in model.capabilities
            and model.enabled
        ]

    def local_models(self) -> List[AIModel]:
        """
        Return local models only.
        """
        return [
            model
            for model in self._models.values()
            if model.is_local and model.enabled
        ]

    def cloud_models(self) -> List[AIModel]:
        """
        Return cloud models only.
        """
        return [
            model
            for model in self._models.values()
            if not model.is_local and model.enabled
        ]