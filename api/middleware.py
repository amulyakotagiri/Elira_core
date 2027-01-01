from __future__ import annotations

import time
import uuid
from collections import defaultdict, deque

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class TrafficControlMiddleware(BaseHTTPMiddleware):
    """
    Lightweight AI-gateway-style middleware for ELIRA:
    - Enforces per-user (X-User-ID or IP) sliding-window rate limits.
    - Injects X-Request-ID, X-Process-Time-Ms, and X-RateLimit-* headers.
    - Returns 429 Too Many Requests with Retry-After when quota is exceeded.
    """

    def __init__(
        self,
        app,
        max_requests: int = 30,
        window_seconds: int = 60,
        exempt_paths: tuple[str, ...] = ("/health", "/docs", "/openapi.json", "/redoc"),
    ):
        super().__init__(app)
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.exempt_paths = exempt_paths
        self._buckets: dict[str, deque[float]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        start = time.perf_counter()

        # Skip rate limiting on health/docs endpoints
        if request.url.path in self.exempt_paths:
            response = await call_next(request)
            response.headers["X-Request-ID"] = request_id
            return response

        # Identify caller by X-User-ID (future JWT sub) or fallback to client IP
        client_id = request.headers.get("X-User-ID") or (
            request.client.host if request.client else "unknown"
        )
        now = time.time()
        bucket = self._buckets[client_id]

        while bucket and now - bucket[0] > self.window_seconds:
            bucket.popleft()

        remaining = max(0, self.max_requests - len(bucket))
        reset_at = int((bucket[0] + self.window_seconds) if bucket else (now + self.window_seconds))

        if len(bucket) >= self.max_requests:
            retry_after = max(1, int(reset_at - now))
            return JSONResponse(
                status_code=429,
                content={
                    "detail": f"Rate limit exceeded ({self.max_requests} requests/{self.window_seconds}s).",
                    "request_id": request_id,
                },
                headers={
                    "X-Request-ID": request_id,
                    "X-RateLimit-Limit": str(self.max_requests),
                    "X-RateLimit-Remaining": "0",
                    "X-RateLimit-Reset": str(reset_at),
                    "Retry-After": str(retry_after),
                },
            )

        bucket.append(now)
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - start) * 1000

        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.2f}"
        response.headers["X-RateLimit-Limit"] = str(self.max_requests)
        response.headers["X-RateLimit-Remaining"] = str(max(0, remaining - 1))
        response.headers["X-RateLimit-Reset"] = str(reset_at)
        return response
