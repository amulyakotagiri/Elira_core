from typing import Callable

from ai.manager.health_monitor import ModelHealth
from ai.models.model import AIModel


class FallbackManager:
    """
    Handles automatic model fallback.
    """

    def __init__(self):

        self.health = {}

    def register_model(self, model: AIModel):

        if model.name not in self.health:

            self.health[model.name] = ModelHealth(
                model=model.name
            )

    def get_health(self, model: AIModel):

        return self.health[model.name]

    def execute(

        self,

        models: list[AIModel],

        callback: Callable[[AIModel], object]

    ):

        last_error = None

        for model in models:

            self.register_model(model)

            status = self.health[model.name]

            if not status.available():

                continue

            try:

                response = callback(model)

                if response.success:

                    status.success(0.5)

                    return response

                else:

                    status.failure()

                    last_error = response.error

            except Exception as e:

                status.failure()

                last_error = str(e)

        raise RuntimeError(

            f"All models failed. Last error: {last_error}"

        )