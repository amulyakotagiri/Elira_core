from ai.capabilities.capability import Capability

from ai.models.model import AIModel

from ai.ranking.evaluator import ModelEvaluator


models = [

    AIModel(

        name="DeepSeek",

        provider="OpenRouter",

        capabilities=[

            Capability.CREATIVE_WRITING

        ],

        context_window=128000,

        max_output_tokens=8192,

        supports_streaming=True,

        supports_tools=True,

        supports_json=True,

        is_local=False,

        priority=1

    ),

    AIModel(

        name="Gemma",

        provider="OpenRouter",

        capabilities=[

            Capability.CREATIVE_WRITING

        ],

        context_window=32000,

        max_output_tokens=8192,

        supports_streaming=True,

        supports_tools=False,

        supports_json=False,

        is_local=False,

        priority=2

    ),

    AIModel(

        name="GPT OSS",

        provider="OpenRouter",

        capabilities=[

            Capability.CREATIVE_WRITING

        ],

        context_window=64000,

        max_output_tokens=8192,

        supports_streaming=True,

        supports_tools=True,

        supports_json=True,

        is_local=False,

        priority=3

    )

]


evaluator = ModelEvaluator()

ranked = evaluator.rank(

    models,

    Capability.CREATIVE_WRITING

)

print()

print("Ranking\n")

for model, score in ranked:

    print(

        model.name,

        "->",

        score

    )

print()

print("Best Model\n")

print(

    evaluator.best(

        models,

        Capability.CREATIVE_WRITING

    )

)