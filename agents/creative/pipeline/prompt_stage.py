from prompts.prompt_builder import PromptBuilder


class PromptStage:
    """
    Builds the final AI prompt from the project context.
    """

    def __init__(self):
        self.builder = PromptBuilder()

    def run(self, pipeline_context):

        pipeline_context.prompt = self.builder.build(
            pipeline_context.project_context,
            pipeline_context.user_request
        )

        print("✓ Prompt built.")

        return pipeline_context