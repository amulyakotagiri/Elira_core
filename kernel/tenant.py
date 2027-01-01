from __future__ import annotations

import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path

from kernel.security import SecurityError
from kernel.storage import StorageManager

TENANT_ID_PATTERN = re.compile(r"^[a-zA-Z0-9_-]{3,40}$")

# daily_requests = None means unlimited
PLAN_LIMITS = {
    "free": {"daily_requests": 20, "max_chain_steps": 1},
    "pro": {"daily_requests": 500, "max_chain_steps": 3},
    "owner": {"daily_requests": None, "max_chain_steps": 3},
}


def _get_admin_users() -> set[str]:
    raw = os.getenv("ELIRA_ADMIN_USERS", "")
    return {u.strip() for u in raw.split(",") if u.strip()}


def _is_pilot_mode() -> bool:
    return os.getenv("ELIRA_PILOT_MODE", "true").strip().lower() in {"1", "true", "yes"}


@dataclass
class TenantContext:
    user_id: str
    plan: str
    workspace: Path
    daily_count: int = 0
    window_start: float = field(default_factory=time.time)


class TenantManager:
    """
    Manages per-user isolation and persistent plan quotas for ELIRA SaaS.
    - Admin/owner users listed in ELIRA_ADMIN_USERS get unlimited access.
    - When ELIRA_PILOT_MODE=true, all other users are forced onto the 'free' tier.
    """

    def __init__(
        self,
        base_workspace: str | Path = r"C:\Users\amuly\Downloads\Elira_core\workspaces",
        storage: StorageManager | None = None,
    ):
        self.base_workspace = Path(base_workspace).resolve()
        self.base_workspace.mkdir(parents=True, exist_ok=True)
        self.storage = storage or StorageManager()

    def _resolve_plan(self, user_id: str, requested_plan: str) -> str:
        if user_id in _get_admin_users():
            return "owner"
        if _is_pilot_mode():
            return "free"
        return requested_plan if requested_plan in {"free", "pro"} else "free"

    def get_context(self, user_id: str, plan: str = "free") -> TenantContext:
        if not TENANT_ID_PATTERN.match(user_id):
            raise SecurityError(
                "Invalid X-User-ID. Use 3-40 alphanumeric characters, hyphens, or underscores."
            )

        resolved_plan = self._resolve_plan(user_id, plan)
        row = self.storage.get_tenant(user_id)

        user_ws = (self.base_workspace / user_id).resolve()
        if not user_ws.is_relative_to(self.base_workspace):
            raise SecurityError("Tenant workspace path escapes base directory.")
        user_ws.mkdir(parents=True, exist_ok=True)

        if row is None:
            tenant = TenantContext(
                user_id=user_id,
                plan=resolved_plan,
                workspace=user_ws,
                daily_count=0,
                window_start=time.time(),
            )
            self.storage.upsert_tenant(
                tenant.user_id,
                tenant.plan,
                str(tenant.workspace),
                tenant.daily_count,
                tenant.window_start,
            )
        else:
            tenant = TenantContext(
                user_id=row["user_id"],
                plan=resolved_plan,
                workspace=Path(row["workspace"]),
                daily_count=row["daily_count"],
                window_start=row["window_start"],
            )
            if row["plan"] != resolved_plan:
                self.storage.upsert_tenant(
                    tenant.user_id,
                    tenant.plan,
                    str(tenant.workspace),
                    tenant.daily_count,
                    tenant.window_start,
                )

        return tenant

    def check_and_increment_quota(
        self, user_id: str, plan: str = "free", requested_steps: int = 1
    ) -> TenantContext:
        tenant = self.get_context(user_id, plan=plan)
        limits = PLAN_LIMITS[tenant.plan]

        now = time.time()
        if now - tenant.window_start >= 86400:
            tenant.daily_count = 0
            tenant.window_start = now

        if requested_steps > limits["max_chain_steps"]:
            raise SecurityError(
                f"Plan '{tenant.plan}' allows up to {limits['max_chain_steps']} agent step(s) per request. "
                "Upgrade to 'pro' for multi-agent chains."
            )

        daily_limit = limits["daily_requests"]
        if daily_limit is not None and tenant.daily_count >= daily_limit:
            raise SecurityError(
                f"Daily quota reached ({daily_limit} requests/day) for plan '{tenant.plan}'."
            )

        tenant.daily_count += 1
        self.storage.upsert_tenant(
            tenant.user_id,
            tenant.plan,
            str(tenant.workspace),
            tenant.daily_count,
            tenant.window_start,
        )
        return tenant
