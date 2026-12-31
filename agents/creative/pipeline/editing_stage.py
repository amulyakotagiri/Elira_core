from editing.structural_editor import StructuralEditor
from editing.developmental_editor import DevelopmentalEditor
from editing.line_editor import LineEditor
from editing.proofreader import Proofreader


class EditingStage:
    """
    Runs the complete editing pipeline.
    """

    def __init__(self):

        self.structural = StructuralEditor()

        self.developmental = DevelopmentalEditor()

        self.line = LineEditor()

        self.proofreader = Proofreader()

    def run(self, pipeline_context):

        if pipeline_context.response is None:

            return pipeline_context

        text = pipeline_context.response.content

        structural = self.structural.review(text)

        developmental = self.developmental.review(text)

        line = self.line.review(text)

        proof = self.proofreader.review(text)

        pipeline_context.editing = {
            "structural": structural,
            "developmental": developmental,
            "line": line,
            "proofreader": proof
        }

        print("âœ“ Editing completed.")

        return pipeline_context