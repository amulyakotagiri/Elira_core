import time


class PipelineExecutor:
    """
    Executes pipeline stages sequentially with timing.
    """

    def execute(self, stages, context):

        for stage in stages:

            print(f"\nRunning Stage: {stage.__class__.__name__}")
            t0 = time.perf_counter()

            context = stage.run(context)

            elapsed = time.perf_counter() - t0
            print(f"  -> {stage.__class__.__name__} took {elapsed:.2f}s")

        return context
