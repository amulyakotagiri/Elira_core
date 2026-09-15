from typing import Callable, Dict, List
import time

from ai.manager.health_monitor import ModelHealth
from ai.models.model import AIModel
from ai.response import AIResponse


class FallbackManager:
    """
    Production fallback manager.

    Model failures affect the model.

    Provider failures affect the provider.

    This distinction is important because one provider
    can have many independent models.
    """

    def __init__(
        self,
        health: Dict[str, ModelHealth],
        provider_health=None
    ):

        self.health = health

        self.provider_health = provider_health

    # =========================================================
    # MODEL HEALTH
    # =========================================================

    def register_model(
        self,
        model: AIModel
    ) -> None:

        if model.name not in self.health:

            self.health[model.name] = ModelHealth(
                model=model.name
            )

    def get_health(
        self,
        model: AIModel
    ) -> ModelHealth:

        self.register_model(model)

        return self.health[
            model.name
        ]

    # =========================================================
    # ERROR CLASSIFICATION
    # =========================================================

    def classify_error(
        self,
        error: str
    ) -> str:

        text = error.lower()

        # -----------------------------------------
        # MODEL-SPECIFIC FAILURE
        # -----------------------------------------

        model_errors = [

            "maximum output token",

            "max output token",

            "max token",

            "no text",

            "empty response",

            "no response",

            "no choices",

            "model not found",

            "model is unavailable",

            "invalid model"
        ]

        for item in model_errors:

            if item in text:

                return "model"

        # -----------------------------------------
        # PROVIDER RATE LIMIT
        # -----------------------------------------

        provider_errors = [

            "429",

            "rate limit",

            "too many requests",

            "quota exceeded",

            "temporarily unavailable",

            "service unavailable",

            "server overloaded"
        ]

        for item in provider_errors:

            if item in text:

                return "provider"

        # -----------------------------------------
        # TEMPORARY NETWORK FAILURE
        # -----------------------------------------

        temporary_errors = [

            "timeout",

            "timed out",

            "connection",

            "502",

            "503",

            "504",

            "500"
        ]

        for item in temporary_errors:

            if item in text:

                return "provider"

        # -----------------------------------------
        # DEFAULT
        # -----------------------------------------

        return "model"

    # =========================================================
    # EXECUTION
    # =========================================================

    def execute(
        self,
        models: List[AIModel],
        callback: Callable[
            [AIModel],
            AIResponse
        ]
    ) -> AIResponse:

        if not models:

            return AIResponse(
                success=False,
                content="",
                model="",
                provider="",
                error=(
                    "No models available "
                    "for this request."
                )
            )

        errors = []

        print()
        print(
            "========== AI MODEL ROUTING =========="
        )

        for index, model in enumerate(
            models,
            start=1
        ):

            # =================================================
            # PROVIDER HEALTH
            # =================================================

            if self.provider_health is not None:

                if not self.provider_health.available(
                    model.provider
                ):

                    print(
                        f"[{index}] SKIP  "
                        f"{model.provider} / "
                        f"{model.name} "
                        f"(provider cooldown active)"
                    )

                    continue

            # =================================================
            # MODEL HEALTH
            # =================================================

            status = self.get_health(
                model
            )

            if not status.available():

                print(
                    f"[{index}] SKIP  "
                    f"{model.provider} / "
                    f"{model.name} "
                    f"(model cooldown active)"
                )

                continue

            # =================================================
            # TRY MODEL
            # =================================================

            print(
                f"[{index}] TRY   "
                f"{model.provider} / "
                f"{model.name}"
            )

            start_time = time.perf_counter()

            try:

                response = callback(
                    model
                )

                latency = (
                    time.perf_counter()
                    - start_time
                )

                # =================================================
                # NO RESPONSE
                # =================================================

                if response is None:

                    status.failure()

                    error_message = (
                        "Provider returned no response."
                    )

                    errors.append(
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    print(
                        f"[{index}] FAIL  "
                        f"{model.provider} / "
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    continue

                # =================================================
                # SUCCESS
                # =================================================

                if response.success:

                    status.success(
                        latency
                    )

                    # Provider is healthy
                    if self.provider_health is not None:

                        self.provider_health.success(
                            model.provider
                        )

                    response.metadata[
                        "latency"
                    ] = latency

                    print(
                        f"[{index}] SUCCESS "
                        f"{model.provider} / "
                        f"{model.name} "
                        f"({latency:.2f}s)"
                    )

                    print(
                        "===================================="
                    )

                    return response

                # =================================================
                # FAILURE
                # =================================================

                error_message = (
                    response.error
                    or "Unknown provider error."
                )

                failure_type = (
                    self.classify_error(
                        error_message
                    )
                )

                # ---------------------------------------------
                # MODEL FAILURE
                # ---------------------------------------------

                if failure_type == "model":

                    status.failure()

                    print(
                        f"[{index}] FAIL  "
                        f"{model.provider} / "
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    print(
                        "        Model marked unhealthy."
                    )

                # ---------------------------------------------
                # PROVIDER FAILURE
                # ---------------------------------------------

                else:

                    status.failure()

                    if self.provider_health is not None:

                        self.provider_health.failure(
                            model.provider,
                            cooldown=60.0
                        )

                    print(
                        f"[{index}] FAIL  "
                        f"{model.provider} / "
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    print(
                        "        Provider placed "
                        "into cooldown."
                    )

                errors.append(
                    f"{model.name}: "
                    f"{error_message}"
                )

                print(
                    "        Trying next available model..."
                )

            # =================================================
            # EXCEPTION
            # =================================================

            except Exception as error:

                error_message = str(
                    error
                )

                failure_type = (
                    self.classify_error(
                        error_message
                    )
                )

                status.failure()

                # ---------------------------------------------
                # MODEL ERROR
                # ---------------------------------------------

                if failure_type == "model":

                    print(
                        f"[{index}] ERROR "
                        f"{model.provider} / "
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    print(
                        "        Model marked unhealthy."
                    )

                # ---------------------------------------------
                # PROVIDER ERROR
                # ---------------------------------------------

                else:

                    if self.provider_health is not None:

                        self.provider_health.failure(
                            model.provider,
                            cooldown=60.0
                        )

                    print(
                        f"[{index}] ERROR "
                        f"{model.provider} / "
                        f"{model.name}: "
                        f"{error_message}"
                    )

                    print(
                        "        Provider placed "
                        "into cooldown."
                    )

                errors.append(
                    f"{model.name}: "
                    f"{error_message}"
                )

                print(
                    "        Trying next available model..."
                )

        # =========================================================
        # ALL FAILED
        # =========================================================

        print(
            "===================================="
        )

        if errors:

            last_error = errors[-1]

        else:

            last_error = (
                "All registered models are "
                "currently unavailable."
            )

        return AIResponse(
            success=False,
            content="",
            model="",
            provider="",
            error=(
                "All models failed. "
                f"Last error: {last_error}"
            )
        )