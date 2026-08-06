from context.project_context import ProjectContext


class ContextBuilder:
    """
    Builds the complete project context.
    """

    def __init__(
        self,
        project_manager,
        chapter_manager,
        character_manager,
        world_builder,
        timeline_manager,
        style_guardian,
        documentation_engine
    ):

        self.project_manager = project_manager

        self.chapter_manager = chapter_manager

        self.character_manager = character_manager

        self.world_builder = world_builder

        self.timeline_manager = timeline_manager

        self.style_guardian = style_guardian

        self.documentation = documentation_engine

    def build(self, project_name):

        context = ProjectContext()

        context.project = project_name

        project = self.project_manager.get_project(project_name)

        if project:

            context.genre = project.genre

        context.characters = self.character_manager.list_characters()

        worlds = self.world_builder.list_worlds()

        if worlds:

            context.world = worlds[0]

        context.timeline = [
            event.title
            for event in self.timeline_manager.get_events()
        ]

        context.style = self.style_guardian.get_style()

        notes = self.documentation.get_notes()

        context.notes = [
            note["text"]
            for note in notes
        ]

        return context