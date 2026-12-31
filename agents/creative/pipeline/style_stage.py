class StyleStage:
    """
    Checks the generated content against
    the project's configured writing style.
    """

    def __init__(self, style_guardian):
        self.guardian = style_guardian

    def run(self, pipeline_context):

        if pipeline_context.response is None:
            return pipeline_context

        if not pipeline_context.response.success:
            return pipeline_context

        result = self.guardian.protect_style(
            pipeline_context.response.content
        )

        pipeline_context.style_report = result

        print("âœ“ Style checked.")

        return pipeline_context