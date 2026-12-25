from ai.manager.health_monitor import ModelHealth


health = ModelHealth(

    model="DeepSeek-V3"

)

print()

print("Initial")

print(health)

health.success(0.8)

health.success(0.6)

health.failure()

health.failure()

health.failure()

print()

print("After Requests")

print(health)

print()

print("Available?")

print(

    health.available()

)

print()

print("Success Rate")

print(

    health.success_rate

)