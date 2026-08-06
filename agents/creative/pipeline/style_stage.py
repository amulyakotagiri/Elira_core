from style.style_guardian import StyleGuardian


class StyleStage:
    """
    Ensures the generated content follows the project's writing style.
    """

    def __init__(self):

        self.guardian = StyleGuardian()

    def run(self, pipeline_context):

        if pipeline_context.response is None:

            return pipeline_context

        result = self.guardian.protect_style(
            pipeline_context.response.content
        )

        pipeline_context.style_report = result

        print("✓ Style checked.")

        return pipeline_context