from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


class InferenceStage:
    """
    Runs AI inference using AIManager.
    """

    def __init__(self, ai_manager):
        self.ai_manager = ai_manager

    def run(self, pipeline_context):

        print("Running Stage: InferenceStage")

        request = AIRequest(
            user_prompt=pipeline_context.prompt,
            capability=Capability.STORY_CONTINUATION,
            temperature=0.7,
            max_tokens=2048
        )

        response = self.ai_manager.generate(request)

        pipeline_context.response = response

        if response.success:
            print("✓ AI inference completed.")
        else:
            print("⚠ AI inference failed.")
            print("Reason:", response.error)

        return pipeline_context