from models.base_model import ModelProfile


deepseek = ModelProfile(
    id="deepseek",
    name="DeepSeek",
    provider="cloud",
    capabilities=[
        "coding",
        "code_generation",
        "debugging",
        "code_review",
        "refactoring",
        "software_engineering",
        "architecture",
        "repository_analysis",
        "long_context_reasoning",
        "technical_reasoning",
        "research",
    ],
    context_window=128000,
    local=False,
)