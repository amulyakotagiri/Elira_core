from schemas.pipeline_context import PipelineContext

from pipeline.pipeline import Pipeline

from pipeline.context_stage import ContextStage
from pipeline.prompt_stage import PromptStage
from pipeline.inference_stage import InferenceStage
from pipeline.style_stage import StyleStage
from pipeline.editing_stage import EditingStage
from pipeline.documentation_stage import DocumentationStage
from pipeline.continuity_stage import ContinuityStage


# --------------------------------------------------
# Temporary Dummy Classes
# (We'll replace these with the real managers later.)
# --------------------------------------------------

class DummyContextBuilder:

    def build(self, project):

        print("Building Project Context")

        from context.project_context import ProjectContext

        ctx = ProjectContext()

        ctx.project = project

        ctx.genre = "Fantasy"

        return ctx


class DummyInference:

    def generate(self, prompt):

        from ai.response import AIResponse

        print("Generating AI Response")

        return AIResponse(

            success=True,

            content="[Mock AI Response]\n\n" + prompt,

            model="Mock",

            provider="Mock",

            tokens_used=10

        )


class DummyContinuity:

    def check_story(self):

        return "Story continuity looks good."


# --------------------------------------------------

pipeline = Pipeline()

pipeline.add_stage(

    ContextStage(

        DummyContextBuilder()

    )

)

pipeline.add_stage(

    PromptStage()

)

pipeline.add_stage(

    InferenceStage(

        DummyInference()

    )

)

pipeline.add_stage(

    StyleStage()

)

pipeline.add_stage(

    ContinuityStage(

        DummyContinuity()

    )

)

pipeline.add_stage(

    EditingStage()

)

pipeline.add_stage(

    DocumentationStage()

)

context = PipelineContext(

    user_request="Continue Chapter 5",

    project="ELIRA Novel"

)

result = pipeline.run(context)

print("\n========== FINAL ==========\n")

print(result.prompt)

print()

print(result.response)

print()

print(result.style_report)

print()

print(result.continuity_report)

print()

print(result.documentation)