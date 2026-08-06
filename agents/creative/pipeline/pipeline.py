from pipeline.executor import PipelineExecutor


class Pipeline:
    """
    Executes all pipeline stages.
    """

    def __init__(self):

        self.stages = []

        self.executor = PipelineExecutor()

    def add_stage(self, stage):

        self.stages.append(stage)

    def run(self, context):

        return self.executor.execute(
            self.stages,
            context
        )