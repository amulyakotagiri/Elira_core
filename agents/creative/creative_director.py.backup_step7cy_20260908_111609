from creative_state import CreativeState

from creative_manager import CreativeManager

from continuity.continuity_engine import ContinuityEngine

from writing.writing_assistant import WritingAssistant

from style.style_guardian import StyleGuardian

from documentation.documentation_engine import DocumentationEngine

from editing.structural_editor import StructuralEditor

from editing.developmental_editor import DevelopmentalEditor

from editing.line_editor import LineEditor

from editing.proofreader import Proofreader


class CreativeDirector:

    def __init__(self):

        self.state = CreativeState()

        self.projects = CreativeManager()

        self.writer = WritingAssistant()

        self.style = StyleGuardian()

        self.documentation = DocumentationEngine()

        self.structural = StructuralEditor()

        self.developmental = DevelopmentalEditor()

        self.line = LineEditor()

        self.proofreader = Proofreader()

        self.continuity = None

    def attach_continuity(self, continuity):

        self.continuity = continuity

    def handle(self, prompt):

        print("\n========= Creative Director =========")

        if self.continuity:

            print(self.continuity.check_timeline())

        result = self.writer.continue_scene(prompt)

        print("\nWriting Completed.")

        self.documentation.add_note(
            "Writing Session",
            f"Prompt: {prompt}"
        )

        self.structural.review(result)

        self.developmental.review(result)

        self.line.review(result)

        self.proofreader.review(result)

        print("Editing Completed.")

        print("Documentation Updated.")

        return result