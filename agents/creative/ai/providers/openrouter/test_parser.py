from ai.providers.openrouter.parser import OpenRouterParser


sample = {

    "model": "deepseek/deepseek-chat-v3-0324:free",

    "choices": [

        {

            "message": {

                "content": "Hello from OpenRouter"

            },

            "finish_reason": "stop"

        }

    ],

    "usage": {

        "total_tokens": 123

    }

}

response = OpenRouterParser.parse(sample)

print()

print(response)