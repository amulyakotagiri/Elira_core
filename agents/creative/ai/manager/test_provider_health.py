from ai.manager.provider_health_manager import (
    ProviderHealthManager
)


print()
print("========================================")
print("ELIRA PROVIDER HEALTH TEST")
print("========================================")


manager = ProviderHealthManager()


# ========================================
# REGISTER PROVIDERS
# ========================================

providers = [
    "Gemini",
    "Groq",
    "HuggingFace",
    "OpenRouter"
]


for provider in providers:

    manager.register(
        provider
    )


# ========================================
# INITIAL STATUS
# ========================================

print()
print("INITIAL PROVIDER STATUS")

for status in manager.list_status():

    print(
        status["provider"],
        "->",
        status["status"]
    )


# ========================================
# SIMULATE GEMINI FAILURE
# ========================================

print()
print("Simulating Gemini failure...")


manager.failure(
    "Gemini",
    cooldown=10
)


# ========================================
# STATUS AFTER FAILURE
# ========================================

print()
print("AFTER GEMINI FAILURE")

for status in manager.list_status():

    print(
        status["provider"],
        "->",
        status["status"]
    )


# ========================================
# CHECK AVAILABILITY
# ========================================

print()
print("Availability")

print(
    "Gemini:",
    manager.available("Gemini")
)

print(
    "Groq:",
    manager.available("Groq")
)

print(
    "OpenRouter:",
    manager.available("OpenRouter")
)


# ========================================
# RECOVER GEMINI
# ========================================

print()
print("Recovering Gemini...")


manager.success(
    "Gemini"
)


# ========================================
# FINAL STATUS
# ========================================

print()
print("FINAL PROVIDER STATUS")

for status in manager.list_status():

    print(
        status["provider"],
        "->",
        status["status"]
    )


print()
print("========================================")
print("TEST COMPLETE")
print("========================================")