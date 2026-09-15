import time
from typing import Callable, TypeVar


T = TypeVar("T")


class RetryPolicy:
    """
    Production retry policy.

    Retry transient failures.

    Do not repeatedly retry permanent
    model/provider failures.
    """

    def __init__(
        self,
        max_retries: int = 2,
        base_delay: float = 1.0,
        max_delay: float = 8.0
    ):

        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay

    def classify(
        self,
        error: str | None
    ) -> str:

        if not error:
            return "success"

        text = error.lower()

        # --------------------------------
        # RATE LIMIT
        # --------------------------------

        if (
            "429" in text
            or "rate limit" in text
            or "too many requests" in text
        ):
            return "rate_limit"

        # --------------------------------
        # TEMPORARY SERVER ERRORS
        # --------------------------------

        if any(
            code in text
            for code in [
                "500",
                "502",
                "503",
                "504"
            ]
        ):
            return "temporary"

        # --------------------------------
        # NETWORK / TIMEOUT
        # --------------------------------

        if any(
            word in text
            for word in [
                "timeout",
                "timed out",
                "connection",
                "temporarily unavailable",
                "service unavailable",
                "overloaded"
            ]
        ):
            return "temporary"

        # --------------------------------
        # MODEL OUTPUT FAILURE
        # --------------------------------

        if any(
            word in text
            for word in [
                "maximum output token",
                "max token",
                "no text",
                "empty response",
                "no response",
                "no choices"
            ]
        ):
            return "model_failure"

        # --------------------------------
        # AUTHENTICATION
        # --------------------------------

        if any(
            word in text
            for word in [
                "401",
                "unauthorized",
                "invalid api key",
                "authentication"
            ]
        ):
            return "permanent"

        # --------------------------------
        # NOT FOUND / BAD REQUEST
        # --------------------------------

        if any(
            word in text
            for word in [
                "400",
                "404",
                "invalid model",
                "not found",
                "bad request"
            ]
        ):
            return "permanent"

        # --------------------------------
        # UNKNOWN
        # --------------------------------

        return "temporary"

    def delay(
        self,
        attempt: int
    ) -> float:

        delay = self.base_delay * (
            2 ** attempt
        )

        return min(
            delay,
            self.max_delay
        )

    def execute(
        self,
        callback: Callable[[], T],
        error_getter: Callable[
            [T],
            str | None
        ] | None = None
    ) -> T:

        last_result = None

        for attempt in range(
            self.max_retries + 1
        ):

            try:

                result = callback()

                if error_getter is None:

                    return result

                error = error_getter(
                    result
                )

                if not error:

                    return result

                failure_type = self.classify(
                    error
                )

                # --------------------------------
                # DO NOT RETRY PERMANENT ERRORS
                # --------------------------------

                if failure_type == "permanent":

                    return result

                # --------------------------------
                # DO NOT RETRY MODEL OUTPUT ERRORS
                # --------------------------------

                if failure_type == "model_failure":

                    return result

                last_result = result

            except Exception as error:

                error_text = str(error)

                failure_type = self.classify(
                    error_text
                )

                if failure_type in (
                    "permanent",
                    "model_failure"
                ):

                    raise

                raise

            if attempt >= self.max_retries:

                return last_result

            wait_time = self.delay(
                attempt
            )

            print(
                f"        Retry "
                f"{attempt + 1}/"
                f"{self.max_retries} "
                f"in {wait_time:.1f}s..."
            )

            time.sleep(
                wait_time
            )

        return last_result