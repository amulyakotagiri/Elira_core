from prompts.prompt_builder import PromptBuilder


class PromptStage:
    """
    Builds the final AI prompt from the project context for story requests,
    or passes standalone creative requests (e.g. poems, songs) straight through.
    """

    STORY_KEYWORDS = {
        "chapter", "novel", "continue", "scene", "story", "silas",
        "vault", "archivist", "protagonist", "plot", "manuscript",
    }

    def __init__(self):
        self.builder = PromptBuilder()

    def _is_story_request(self, text: str) -> bool:
        lower = (text or "").lower()
        return any(kw in lower for kw in self.STORY_KEYWORDS)

    def run(self, pipeline_context):
        if self._is_story_request(pipeline_context.user_request):
            pipeline_context.prompt = self.builder.build(
                pipeline_context.project_context,
                pipeline_context.user_request
            )
            print("✓ Prompt built (novel mode).")
        else:
            pipeline_context.prompt = pipeline_context.user_request
            print("✓ Prompt built (standalone mode).")

        return pipeline_context
