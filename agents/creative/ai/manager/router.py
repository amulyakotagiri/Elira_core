from typing import Dict, List, Optional

from ai.capabilities.capability import Capability
from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.ranking.evaluator import ModelEvaluator
from ai.manager.health_monitor import ModelHealth


class AIRouter:
    """
    Production model router.

    Responsibilities:

    - Find models supporting a capability.
    - Rank models.
    - Keep disabled models out.
    - Return models in ranked order.
    - Health/cooldown decisions are handled by FallbackManager.
    """

    def __init__(
        self,
        registry: ModelRegistry,
        health: Optional[Dict[str, ModelHealth]] = None
    ):

        self.registry = registry

        self.evaluator = ModelEvaluator()

        if health is None:
            self.health = {}
        else:
            self.health = health

    def _get_health(
        self,
        model: AIModel
    ) -> ModelHealth:

        if model.name not in self.health:

            self.health[model.name] = ModelHealth(
                model=model.name
            )

        return self.health[model.name]

    def models_for(
        self,
        capability: Capability
    ) -> List[AIModel]:

        models = self.registry.models_for_capability(
            capability
        )

        if not models:
            return []

        ranked = self.evaluator.rank(
            models,
            capability
        )

        available_models = []

        for model, score in ranked:

            # Disabled models are never routed.
            if not model.enabled:
                continue

            # IMPORTANT:
            # Do NOT remove unhealthy/cooldown models here.
            #
            # FallbackManager needs to see all ranked models
            # so it can decide whether to skip or retry them.

            self._get_health(model)

            available_models.append(model)

        return available_models

    def record_success(
        self,
        model: AIModel,
        latency: float
    ) -> None:

        health = self._get_health(model)

        health.success(latency)

    def record_failure(
        self,
        model: AIModel
    ) -> None:

        health = self._get_health(model)

        health.failure()