class InferenceStage:
    """
    Sends the generated prompt to the inference engine
    and stores the AI response in PipelineContext.
    """

    def __init__(self, inference_engine):
        self.inference_engine = inference_engine

    def run(self, pipeline_context):

        if pipeline_context.prompt is None:
            raise ValueError(
                "Pipeline prompt is missing. "
                "PromptStage must run before InferenceStage."
            )

        pipeline_context.response = self.inference_engine.generate(
            pipeline_context.prompt
        )

        print("✓ AI inference completed.")

        return pipeline_context