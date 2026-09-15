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

from memory.memory_manager import MemoryManager

from context.context_builder import ContextBuilder

from chapter.chapter_manager import ChapterManager
from character.character_manager import CharacterManager
from world.world_builder import WorldBuilder
from timeline.timeline_manager import TimelineManager

from schemas.pipeline_context import PipelineContext

from pipeline.pipeline import Pipeline
from pipeline.context_stage import ContextStage
from pipeline.prompt_stage import PromptStage
from pipeline.inference_stage import InferenceStage
from pipeline.style_stage import StyleStage
from pipeline.continuity_stage import ContinuityStage
from pipeline.editing_stage import EditingStage
from pipeline.documentation_stage import DocumentationStage
from pipeline.chapter_save_stage import ChapterSaveStage

from manuscript.manuscript import Manuscript
from manuscript.exporter import ManuscriptExporter

from ai.manager.ai_manager import AIManager
from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.openrouter.provider import OpenRouterProvider
from ai.providers.openrouter.register import OpenRouterRegistrar

from ai.providers.gemini.provider import GeminiProvider
from ai.providers.gemini.register import GeminiRegistrar

from ai.providers.groq.provider import GroqProvider
from ai.providers.groq.register import GroqRegistrar

from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.huggingface.register import HuggingFaceRegistrar


class CreativeDirector:

    def __init__(self):

        self.state = CreativeState()

        self.projects = CreativeManager()

        self.chapters = ChapterManager()

        self.characters = CharacterManager()

        self.world = WorldBuilder()

        self.timeline = TimelineManager()

        self.writer = WritingAssistant()

        self.style = StyleGuardian()

        self.documentation = DocumentationEngine()

        self.structural = StructuralEditor()

        self.developmental = DevelopmentalEditor()

        self.line = LineEditor()

        self.proofreader = Proofreader()

        self.memory = MemoryManager()

        self.context_builder = ContextBuilder(
            project_manager=self.projects,
            chapter_manager=self.chapters,
            character_manager=self.characters,
            world_builder=self.world,
            timeline_manager=self.timeline,
            style_guardian=self.style,
            documentation_engine=self.documentation,
            memory_manager=self.memory
        )

        # -------------------------------------------------
        # CONTINUITY ENGINE
        # -------------------------------------------------

        self.continuity = ContinuityEngine(
            character_manager=self.characters,
            world_builder=self.world,
            timeline_manager=self.timeline
        )

        # -------------------------------------------------
        # MANUSCRIPT
        # -------------------------------------------------

        self.manuscript = Manuscript(
            title="ELIRA Manuscript",
            author="",
            genre=""
        )

        self.manuscript_exporter = ManuscriptExporter()

        # -------------------------------------------------
        # AI REGISTRIES
        # -------------------------------------------------

        self.model_registry = ModelRegistry()

        OpenRouterRegistrar().register(
            self.model_registry
        )

        GeminiRegistrar().register(
            self.model_registry
        )

        GroqRegistrar().register(
            self.model_registry
        )

        HuggingFaceRegistrar().register(
            self.model_registry
        )

        self.provider_registry = ProviderRegistry()

        self.provider_registry.register(
            OpenRouterProvider()
        )

        self.provider_registry.register(
            GeminiProvider()
        )

        self.provider_registry.register(
            GroqProvider()
        )

        self.provider_registry.register(
            HuggingFaceProvider()
        )

        # -------------------------------------------------
        # AI MANAGER
        # -------------------------------------------------

        self.ai_manager = AIManager(
            self.model_registry,
            self.provider_registry
        )

        # -------------------------------------------------
        # PIPELINE
        # -------------------------------------------------

        self.pipeline = Pipeline()

        self._build_pipeline()

    # =====================================================
    # PROJECT MANAGEMENT
    # =====================================================

    def create_project(self, title, genre):

        project = self.projects.create_project(
            title,
            genre
        )

        self.state.current_project = project.title

        self.manuscript.title = project.title
        self.manuscript.genre = project.genre

        self._restore_manuscript_chapters()

        return project

    def open_project(self, title):

        project = self.projects.get_project(
            title
        )

        if project is None:

            raise ValueError(
                f"Project '{title}' was not found."
            )

        self.state.current_project = project.title

        self.manuscript.title = project.title
        self.manuscript.genre = project.genre

        self._restore_manuscript_chapters()

        return project

    def save_project(self):

        if not self.state.current_project:

            raise ValueError(
                "No current project is selected."
            )

        project = self.projects.get_project(
            self.state.current_project
        )

        if project is None:

            raise ValueError(
                f"Project '{self.state.current_project}' "
                "was not found."
            )

        project.genre = self.manuscript.genre

        self.projects.save_project(
            project
        )

        return project

    def list_projects(self):

        return self.projects.list_projects()

    # =====================================================
    # PIPELINE
    # =====================================================

    def _build_pipeline(self):

        self.pipeline = Pipeline()

        self.pipeline.add_stage(
            ContextStage(
                self.context_builder
            )
        )

        self.pipeline.add_stage(
            PromptStage()
        )

        self.pipeline.add_stage(
            InferenceStage(
                self.ai_manager
            )
        )

        self.pipeline.add_stage(
            StyleStage(
                self.style
            )
        )

        self.pipeline.add_stage(
            ContinuityStage(
                self.continuity
            )
        )

        self.pipeline.add_stage(
            EditingStage()
        )

        self.pipeline.add_stage(
            DocumentationStage()
        )

        self.pipeline.add_stage(
            ChapterSaveStage(
                self.chapters,
                self.memory,
                self.manuscript
            )
        )


    def _restore_manuscript_chapters(self):
        """
        Restore persisted non-empty chapters from ChapterManager
        into the current in-memory Manuscript.
        """
        self.manuscript.chapters.clear()

        for chapter in self.chapters.chapters.values():
            if not chapter.draft:
                continue

            self.manuscript.add_chapter(
                number=chapter.number,
                content=chapter.draft,
                title=chapter.title
            )
    def attach_continuity(self, continuity):

        self.continuity = continuity

        self._build_pipeline()

    def attach_context_builder(self, context_builder):

        self.context_builder = context_builder

        self._build_pipeline()

    # =====================================================
    # CREATIVE REQUEST
    # =====================================================

    def handle(self, prompt):

        print("\n========= Creative Director =========")

        project_name = self.state.current_project or ""

        pipeline_context = PipelineContext(
            user_request=prompt,
            project=project_name
        )

        result = self.pipeline.run(
            pipeline_context
        )

        if result.response and result.response.success:

            print(
                "\n========= Creative Director Completed ========="
            )

            return result.response.content

        print(
            "\n⚠ Creative Director pipeline did not produce "
            "a successful AI response."
        )

        if result.response:

            print(
                "Reason:",
                result.response.error
            )

        return ""



