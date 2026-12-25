from enum import Enum


class MemoryScope(str, Enum):
    """
    Visibility boundary for ELIRA memories.
    """

    PRIVATE = "private"
    PROJECT = "project"
    GLOBAL = "global"
    SESSION = "session"


def can_access(
    memory_scope: str,
    *,
    agent_id: str | None = None,
    owner_id: str | None = None,
    project_id: str | None = None,
    memory_agent_id: str | None = None,
    memory_owner_id: str | None = None,
    memory_project_id: str | None = None,
) -> bool:
    """
    ELIRA memory access policy.

    PRIVATE:
        Requester must match the memory owner or agent.

    PROJECT:
        Requester must provide the same project ID
        as the memory.

    GLOBAL:
        Accessible to authorized agents.

    SESSION:
        Accessible to the active session layer.
    """

    scope = str(memory_scope).lower()

    # =========================================================
    # GLOBAL
    # =========================================================

    if scope == MemoryScope.GLOBAL.value:

        return True

    # =========================================================
    # PRIVATE
    # =========================================================

    if scope == MemoryScope.PRIVATE.value:

        if not agent_id and not owner_id:
            return False

        if memory_owner_id:

            if owner_id == memory_owner_id:
                return True

            if agent_id == memory_owner_id:
                return True

        if memory_agent_id:

            if agent_id == memory_agent_id:
                return True

        return False

    # =========================================================
    # PROJECT
    # =========================================================

    if scope == MemoryScope.PROJECT.value:

        if not project_id:
            return False

        if not memory_project_id:
            return False

        return (
            project_id
            == memory_project_id
        )

    # =========================================================
    # SESSION
    # =========================================================

    if scope == MemoryScope.SESSION.value:

        return True

    # =========================================================
    # UNKNOWN SCOPE
    # =========================================================

    return False