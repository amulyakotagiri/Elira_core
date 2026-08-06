class PipelineExecutor:
    """
    Executes pipeline stages sequentially.
    """

    def execute(self, stages, context):

        for stage in stages:

            print(f"\nRunning Stage: {stage.__class__.__name__}")

            context = stage.run(context)

        return context