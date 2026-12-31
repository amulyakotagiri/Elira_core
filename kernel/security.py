from __future__ import annotations

import re
import time
from collections import deque
from pathlib import Path


SECRET_PATTERNS = [
    re.compile(r"gsk_[A-Za-z0-9]{20,}"),      # Groq API keys
    re.compile(r"hf_[A-Za-z0-9]{20,}"),       # HuggingFace tokens
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),     # OpenAI / similar keys
    re.compile(r"Bearer\s+[A-Za-z0-9._-]+", re.IGNORECASE),
]

BLOCKED_FILENAMES = {".env", "id_rsa", "id_ed25519"}
BLOCKED_EXTENSIONS = {".pem", ".key", ".p12", ".pfx"}


class SecurityError(ValueError):
    """Raised when a request violates ELIRA security guardrails."""


class SecurityGuard:
    def __init__(
        self,
        max_prompt_chars: int = 4000,
        max_requests_per_minute: int = 30,
        allowed_workspace: str | Path | None = None,
    ):
        self.max_prompt_chars = max_prompt_chars
        self.max_requests_per_minute = max_requests_per_minute
        self.allowed_workspace = Path(allowed_workspace).resolve() if allowed_workspace else None
        self._request_times: deque[float] = deque()

    def check_rate_limit(self) -> None:
        now = time.monotonic()
        while self._request_times and now - self._request_times[0] > 60.0:
            self._request_times.popleft()
        if len(self._request_times) >= self.max_requests_per_minute:
            raise SecurityError(
                f"Rate limit exceeded ({self.max_requests_per_minute} requests/minute)."
            )
        self._request_times.append(now)

    def sanitize_prompt(self, prompt: str) -> str:
        if not prompt or not prompt.strip():
            raise SecurityError("Prompt cannot be empty.")
        cleaned = prompt.strip()
        if len(cleaned) > self.max_prompt_chars:
            raise SecurityError(
                f"Prompt exceeds maximum allowed length ({self.max_prompt_chars} chars)."
            )
        return self.redact_secrets(cleaned)

    def redact_secrets(self, text: str) -> str:
        redacted = text
        for pattern in SECRET_PATTERNS:
            redacted = pattern.sub("[REDACTED_SECRET]", redacted)
        return redacted

    def validate_agent_sequence(self, sequence: list[str], registered_names: set[str], max_steps: int) -> list[str]:
        valid: list[str] = []
        for name in sequence[:max_steps]:
            if name not in registered_names:
                raise SecurityError(f"Unknown or disallowed agent: '{name}'")
            valid.append(name)
        if not valid:
            raise SecurityError("No valid agents in execution sequence.")
        return valid

    def validate_path(self, target_path: str | Path) -> Path:
        resolved = Path(target_path).resolve()
        if resolved.name.lower() in BLOCKED_FILENAMES or resolved.suffix.lower() in BLOCKED_EXTENSIONS:
            raise SecurityError(f"Access to sensitive file blocked: '{resolved.name}'")
        if self.allowed_workspace and not resolved.is_relative_to(self.allowed_workspace):
            raise SecurityError(f"Path escapes allowed workspace: '{resolved}'")
        return resolved
