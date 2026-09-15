from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class ModelHealth:

    model: str

    healthy: bool = True

    total_requests: int = 0
    successful_requests: int = 0
    failed_requests: int = 0

    consecutive_failures: int = 0

    average_latency: float = 0.0

    last_success: datetime | None = None
    last_failure: datetime | None = None

    cooldown_until: datetime | None = None

    failure_reason: str | None = None

    def success(self, latency: float):

        self.total_requests += 1
        self.successful_requests += 1

        self.consecutive_failures = 0

        self.last_success = datetime.now()

        self.healthy = True
        self.cooldown_until = None
        self.failure_reason = None

        if self.average_latency == 0:

            self.average_latency = latency

        else:

            self.average_latency = (
                self.average_latency * 0.8
                + latency * 0.2
            )

    def failure(
        self,
        reason: str = "",
        cooldown_seconds: int = 60
    ):

        self.total_requests += 1
        self.failed_requests += 1

        self.consecutive_failures += 1

        self.last_failure = datetime.now()

        self.failure_reason = reason

        self.healthy = False

        self.cooldown_until = (
            datetime.now()
            + timedelta(seconds=cooldown_seconds)
        )

    @property
    def success_rate(self):

        if self.total_requests == 0:

            return 100.0

        return (
            self.successful_requests
            / self.total_requests
        ) * 100

    def available(self):

        if self.healthy:

            return True

        if self.cooldown_until is None:

            return False

        if datetime.now() >= self.cooldown_until:

            self.healthy = True

            self.consecutive_failures = 0

            self.cooldown_until = None

            self.failure_reason = None

            return True

        return False