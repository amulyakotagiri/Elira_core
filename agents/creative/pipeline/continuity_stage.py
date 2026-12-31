from continuity.continuity_engine import ContinuityEngine


class ContinuityStage:
    """
    Runs story continuity checks.
    """

    def __init__(self, continuity: ContinuityEngine):

        self.continuity = continuity

    def run(self, pipeline_context):

        report = self.continuity.check_story()

        pipeline_context.continuity_report = report

        print("âœ“ Continuity checked.")

        return pipeline_context