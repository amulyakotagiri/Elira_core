import time
from dataclasses import dataclass


@dataclass
class ProviderHealth:
    """
    Circuit breaker state for one AI provider.

    CLOSED:
        Provider is healthy and requests are allowed.

    OPEN:
        Provider has failed repeatedly.
        Requests are blocked temporarily.

    HALF_OPEN:
        Cooldown has expired.
        One request is allowed to test recovery.
    """

    provider: str

    failures: int = 0
    consecutive_failures: int = 0

    last_failure: float = 0.0
    cooldown_until: float = 0.0

    total_successes: int = 0
    total_failures: int = 0

    state: str = "CLOSED"

    failure_threshold: int = 3

    # =========================================================
    # AVAILABILITY
    # =========================================================

    def available(self) -> bool:

        now = time.time()

        # Provider is healthy.
        if self.state == "CLOSED":
            return True

        # Provider is OPEN but cooldown has expired.
        if self.state == "OPEN":

            if now >= self.cooldown_until:

                self.state = "HALF_OPEN"

                return True

            return False

        # HALF_OPEN allows one recovery request.
        if self.state == "HALF_OPEN":
            return True

        return False

    # =========================================================
    # SUCCESS
    # =========================================================

    def success(self) -> None:

        self.total_successes += 1

        self.consecutive_failures = 0

        self.cooldown_until = 0.0

        self.state = "CLOSED"

    # =========================================================
    # FAILURE
    # =========================================================

    def failure(
        self,
        cooldown: float = 60.0
    ) -> None:

        self.failures += 1

        self.total_failures += 1

        self.consecutive_failures += 1

        self.last_failure = time.time()

        # -----------------------------------------------------
        # OPEN CIRCUIT AFTER FAILURE THRESHOLD
        # -----------------------------------------------------

        if (
            self.consecutive_failures
            >= self.failure_threshold
        ):

            self.state = "OPEN"

            self.cooldown_until = (
                time.time() + cooldown
            )

        # -----------------------------------------------------
        # FIRST FAILURES
        # -----------------------------------------------------

        else:

            self.state = "CLOSED"

    # =========================================================
    # FORCE OPEN
    # =========================================================

    def force_open(
        self,
        cooldown: float = 60.0
    ) -> None:

        self.state = "OPEN"

        self.cooldown_until = (
            time.time() + cooldown
        )

    # =========================================================
    # FORCE CLOSE
    # =========================================================

    def force_close(self) -> None:

        self.state = "CLOSED"

        self.consecutive_failures = 0

        self.cooldown_until = 0.0

    # =========================================================
    # COOLDOWN
    # =========================================================

    def remaining_cooldown(self) -> float:

        remaining = (
            self.cooldown_until
            - time.time()
        )

        return max(
            0.0,
            remaining
        )

    # =========================================================
    # STATUS
    # =========================================================

    def status(self) -> str:

        if self.state == "OPEN":

            remaining = (
                self.remaining_cooldown()
            )

            if remaining <= 0:

                self.state = "HALF_OPEN"

                return "HALF_OPEN"

            return (
                f"OPEN "
                f"({remaining:.0f}s)"
            )

        return self.state