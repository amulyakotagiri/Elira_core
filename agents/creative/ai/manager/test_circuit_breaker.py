import time

from ai.manager.provider_health_manager import (
    ProviderHealthManager
)


print()
print("========================================")
print("ELIRA CIRCUIT BREAKER TEST")
print("========================================")


manager = ProviderHealthManager()


provider = "Gemini"


# ============================================================
# INITIAL STATE
# ============================================================

print()
print("INITIAL STATE")

print(
    provider,
    "->",
    manager.status(provider)
)


# ============================================================
# FAILURE 1
# ============================================================

print()
print("FAILURE 1")

manager.failure(
    provider,
    cooldown=3
)

print(
    provider,
    "->",
    manager.status(provider)
)


# ============================================================
# FAILURE 2
# ============================================================

print()
print("FAILURE 2")

manager.failure(
    provider,
    cooldown=3
)

print(
    provider,
    "->",
    manager.status(provider)
)


# ============================================================
# FAILURE 3
# ============================================================

print()
print("FAILURE 3")

manager.failure(
    provider,
    cooldown=3
)

print(
    provider,
    "->",
    manager.status(provider)
)


# ============================================================
# SHOULD BE OPEN
# ============================================================

print()
print("AFTER FAILURE THRESHOLD")

print(
    "Available:",
    manager.available(provider)
)

print(
    "Status:",
    manager.status(provider)
)


# ============================================================
# WAIT FOR COOLDOWN
# ============================================================

print()
print("Waiting for cooldown...")

time.sleep(4)


# ============================================================
# HALF OPEN
# ============================================================

print()
print("AFTER COOLDOWN")

print(
    "Available:",
    manager.available(provider)
)

print(
    "Status:",
    manager.status(provider)
)


# ============================================================
# RECOVERY
# ============================================================

print()
print("SIMULATING SUCCESSFUL RECOVERY")

manager.success(provider)


print(
    provider,
    "->",
    manager.status(provider)
)

print(
    "Available:",
    manager.available(provider)
)


# ============================================================
# FINAL
# ============================================================

print()
print("========================================")
print("FINAL STATUS")
print("========================================")

for status in manager.list_status():

    print(status)


print()
print("========================================")
print("TEST COMPLETE")
print("========================================")