from models.base_model import ModelProfile


qwen_coder = ModelProfile(
    id="qwen2.5-coder-7b",
    name="Qwen2.5 Coder 7B",
    provider="ollama",
    capabilities=[
        "coding",
        "code_generation",
        "debugging",
        "code_review",
        "software_engineering",
    ],
    context_window=32768,
    local=True,
)