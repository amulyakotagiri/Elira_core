from models.base_model import ModelProfile


glm = ModelProfile(
    id="glm",
    name="GLM",
    provider="cloud",
    capabilities=[
        "reasoning",
        "planning",
        "long_horizon_tasks",
        "agentic_workflows",
        "research",
        "multilingual",
        "analysis",
        "writing",
        "technical_reasoning",
    ],
    context_window=128000,
    local=False,
)