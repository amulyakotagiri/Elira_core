from ai.manager.fallback import FallbackManager


manager = FallbackManager()


models = [

    "DeepSeek-V3",

    "Qwen3-8B",

    "Llama-3.3"

]


def fake_generate(model):

    print(f"Trying {model}")

    if model == "DeepSeek-V3":

        raise Exception("429 Rate Limit")

    if model == "Qwen3-8B":

        raise Exception("Timeout")

    return f"Generated using {model}"


result = manager.execute(

    models,

    fake_generate

)

print()

print(result)