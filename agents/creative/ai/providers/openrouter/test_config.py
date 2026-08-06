from ai.providers.openrouter.config import load_config


config = load_config()

print()

print("API Key")

print(config.api_key[:10] + "...")

print()

print("Base URL")

print(config.base_url)

print()

print("Application")

print(config.app_name)