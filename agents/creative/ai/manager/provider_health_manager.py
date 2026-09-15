from typing import Dict, List

from ai.manager.provider_health import ProviderHealth


class ProviderHealthManager:
    """
    Manages circuit-breaker health for all AI providers.
    """

    def __init__(self):

        self.providers: Dict[
            str,
            ProviderHealth
        ] = {}

    # =========================================================
    # REGISTER
    # =========================================================

    def register(
        self,
        provider: str
    ) -> ProviderHealth:

        if provider not in self.providers:

            self.providers[
                provider
            ] = ProviderHealth(
                provider=provider
            )

        return self.providers[
            provider
        ]

    # =========================================================
    # GET
    # =========================================================

    def get(
        self,
        provider: str
    ) -> ProviderHealth:

        return self.register(
            provider
        )

    # =========================================================
    # AVAILABILITY
    # =========================================================

    def available(
        self,
        provider: str
    ) -> bool:

        health = self.get(
            provider
        )

        return health.available()

    # =========================================================
    # SUCCESS
    # =========================================================

    def success(
        self,
        provider: str
    ) -> None:

        health = self.get(
            provider
        )

        health.success()

    # =========================================================
    # FAILURE
    # =========================================================

    def failure(
        self,
        provider: str,
        cooldown: float = 60.0
    ) -> None:

        health = self.get(
            provider
        )

        health.failure(
            cooldown=cooldown
        )

    # =========================================================
    # FORCE OPEN
    # =========================================================

    def force_open(
        self,
        provider: str,
        cooldown: float = 60.0
    ) -> None:

        health = self.get(
            provider
        )

        health.force_open(
            cooldown=cooldown
        )

    # =========================================================
    # FORCE CLOSE
    # =========================================================

    def force_close(
        self,
        provider: str
    ) -> None:

        health = self.get(
            provider
        )

        health.force_close()

    # =========================================================
    # STATUS
    # =========================================================

    def status(
        self,
        provider: str
    ) -> str:

        return self.get(
            provider
        ).status()

    # =========================================================
    # ALL STATUS
    # =========================================================

    def list_status(self) -> List[dict]:

        result = []

        for provider, health in (
            self.providers.items()
        ):

            result.append(
                {
                    "provider": provider,
                    "status": health.status(),
                    "failures": health.total_failures,
                    "successes": health.total_successes,
                    "consecutive_failures":
                        health.consecutive_failures
                }
            )

        return result