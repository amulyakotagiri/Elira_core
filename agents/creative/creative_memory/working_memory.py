from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class WorkingMemory:
    """
    Session/task memory.

    This is deliberately separate from long-term memory.
    It stores temporary context needed while an agent is working.
    """

    session_id: str
    task_id: Optional[str] = None
    agent_id: Optional[str] = None

    items: list[dict[str, Any]] = field(default_factory=list)

    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)

    def add(
        self,
        content: Any,
        *,
        memory_type: str = "working",
        importance: float = 0.5,
        metadata: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:

        item = {
            "content": content,
            "memory_type": memory_type,
            "importance": float(importance),
            "metadata": metadata or {},
            "created_at": utc_now(),
        }

        self.items.append(item)
        self.updated_at = utc_now()

        return item

    def recent(self, limit: int = 10) -> list[dict[str, Any]]:
        if limit <= 0:
            return []

        return self.items[-limit:]


    # =========================================================
    # REMOVE ONE MEMORY
    # =========================================================

    # =========================================================
    # REMOVE ONE MEMORY
    # =========================================================

    def remove(self, memory) -> bool:
        """
        Remove one Memory object from working memory.

        WorkingMemory stores the Memory object itself inside
        the dictionary's "content" field.
        """

        before = len(self.items)

        remaining = []

        for item in self.items:

            stored = (
                item.get("content")
                if isinstance(item, dict)
                else item
            )

            # The stored content is normally the exact
            # Memory object that was added.
            if stored is memory:
                continue

            # Fallback matching for separately reconstructed
            # Memory objects.
            if (
                hasattr(stored, "category")
                and hasattr(stored, "title")
                and hasattr(stored, "content")
                and hasattr(memory, "category")
                and hasattr(memory, "title")
                and hasattr(memory, "content")
            ):
                if (
                    stored.category == memory.category
                    and stored.title == memory.title
                    and stored.content == memory.content
                ):
                    continue

            remaining.append(item)

        self.items = remaining

        removed = (
            len(self.items) < before
        )

        if removed:
            self.updated_at = utc_now()

        return removed
    def clear(self) -> None:
        self.items.clear()
        self.updated_at = utc_now()

    def size(self) -> int:
        return len(self.items)

    def to_context(self, limit: int = 10) -> str:
        items = self.recent(limit)

        if not items:
            return ""

        lines = []

        for item in items:
            content = str(item.get("content", "")).strip()

            if content:
                lines.append(content)

        return "\n".join(lines)
