from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class CacheEntry:
    value: Any
    created_at: float
    expires_at: Optional[float]
    hits: int = 0


class MemoryCache:
    """
    Fast in-process L1 cache for memory retrieval results.

    The cache is intentionally non-persistent.
    PostgreSQL/pgvector remain the durable memory stores.
    """

    def __init__(self, max_size: int = 256, default_ttl: int = 300):
        self.max_size = max(1, max_size)
        self.default_ttl = max(0, default_ttl)
        self._store: dict[str, CacheEntry] = {}

    def _expired(self, entry: CacheEntry) -> bool:
        return (
            entry.expires_at is not None
            and time.time() >= entry.expires_at
        )

    def get(self, key: str) -> Optional[Any]:
        entry = self._store.get(key)

        if entry is None:
            return None

        if self._expired(entry):
            self._store.pop(key, None)
            return None

        entry.hits += 1
        return entry.value

    def set(
        self,
        key: str,
        value: Any,
        ttl: Optional[int] = None,
    ) -> None:

        if len(self._store) >= self.max_size and key not in self._store:

            oldest_key = min(
                self._store,
                key=lambda k: self._store[k].created_at,
            )

            self._store.pop(oldest_key, None)

        actual_ttl = (
            self.default_ttl
            if ttl is None
            else max(0, ttl)
        )

        expires_at = (
            None
            if actual_ttl == 0
            else time.time() + actual_ttl
        )

        self._store[key] = CacheEntry(
            value=value,
            created_at=time.time(),
            expires_at=expires_at,
        )

    def delete(self, key: str) -> None:
        self._store.pop(key, None)

    def clear(self) -> None:
        self._store.clear()

    def size(self) -> int:
        return len(self._store)

    def stats(self) -> dict:
        return {
            "size": len(self._store),
            "max_size": self.max_size,
            "default_ttl": self.default_ttl,
        }

