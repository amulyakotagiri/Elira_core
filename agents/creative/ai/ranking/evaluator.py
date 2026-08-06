from ai.capabilities.capability import Capability
from ai.models.model import AIModel

from ai.ranking.scorer import ModelScorer


class ModelEvaluator:
    """
    Evaluates and ranks models.
    """

    def __init__(self):

        self.scorer = ModelScorer()

    def rank(

        self,

        models: list[AIModel],

        capability: Capability

    ) -> list[tuple[AIModel, int]]:

        scored = []

        for model in models:

            score = self.scorer.score(

                model,

                capability

            )

            scored.append(

                (

                    model,

                    score

                )

            )

        scored.sort(

            key=lambda x: x[1],

            reverse=True

        )

        return scored

    def best(

        self,

        models: list[AIModel],

        capability: Capability

    ) -> AIModel | None:

        ranked = self.rank(

            models,

            capability

        )

        if not ranked:

            return None

        return ranked[0][0]