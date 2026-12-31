class ContextStage:

    def __init__(self, builder):
        self.builder = builder

    def run(self, pipeline_context):

        pipeline_context.project_context = (
            self.builder.build(
                pipeline_context.project,
                pipeline_context.user_request
            )
        )

        print("âœ“ Project context built.")

        return pipeline_context