from documentation.documentation_engine import DocumentationEngine


class DocumentationStage:
    """
    Stores the writing session.
    """

    def __init__(self):

        self.docs = DocumentationEngine()

    def run(self, pipeline_context):

        self.docs.add_note(

            "Writing Session",

            pipeline_context.user_request

        )

        if pipeline_context.response:

            self.docs.add_note(

                "AI Response",

                pipeline_context.response.content

            )

        pipeline_context.documentation = self.docs.get_notes()

        print("âœ“ Documentation updated.")

        return pipeline_context