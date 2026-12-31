from context.project_context import ProjectContext
import re


class ContextBuilder:
    """
    Builds the complete project context.

    Responsibilities:
        - Project information
        - Current/requested chapter
        - Previous chapter continuity
        - Characters
        - World
        - Timeline
        - Story threads
        - Style
        - Documentation notes
        - Long-term memory
        - Graph-based chapter continuity
    """

    def __init__(
        self,
        project_manager,
        chapter_manager,
        character_manager,
        world_builder,
        timeline_manager,
        style_guardian,
        documentation_engine,
        memory_manager=None,
        story_thread_manager=None,
        project_bible_manager=None
    ):
        self.project_manager = project_manager
        self.chapter_manager = chapter_manager
        self.character_manager = character_manager
        self.world_builder = world_builder
        self.timeline_manager = timeline_manager
        self.style_guardian = style_guardian
        self.documentation = documentation_engine
        self.memory_manager = memory_manager
        self.story_thread_manager = story_thread_manager
        self.project_bible_manager = project_bible_manager

    # =========================================================
    # CHAPTER NUMBER
    # =========================================================

    def _get_requested_chapter_number(self, query):
        """
        Detect an explicitly requested chapter number.

        Examples:
            Chapter 8
            Continue with Chapter 9
            Continue Chapter 10
        """

        if not query:
            return None

        match = re.search(
            r"\bchapter\s+(\d+)\b",
            query,
            re.IGNORECASE
        )

        if not match:
            return None

        try:
            return int(match.group(1))
        except (TypeError, ValueError):
            return None

    # =========================================================
    # PREVIOUS CHAPTER MEMORY
    # =========================================================

    def _get_previous_chapter_memory(
        self,
        chapter_number,
        project_name
    ):
        """
        Retrieve the immediately previous chapter.

        The graph is used first.

        Example:

            Chapter 10
                 |
               FOLLOWS
                 |
            Chapter 11

        When building Chapter 11 context, this method
        retrieves Chapter 10.
        """

        if not self.memory_manager:
            return None

        try:
            chapter_number = int(chapter_number)
        except (TypeError, ValueError):
            return None

        previous_number = chapter_number - 1

        if previous_number < 1:
            return None

        previous_title = f"Chapter {previous_number}"

        # =====================================================
        # FIRST: FIND THE PREVIOUS CHAPTER MEMORY
        # =====================================================

        previous_memory = None

        try:

            for memory in self.memory_manager.database.all():

                if (
                    memory.category == "Chapter"
                    and
                    memory.title == previous_title
                ):

                    memory_project = getattr(
                        memory,
                        "project_id",
                        None
                    )

                    if (
                        memory_project is not None
                        and
                        memory_project != project_name
                    ):
                        continue

                    previous_memory = memory
                    break

        except Exception as error:

            print(
                f"âš  Previous chapter memory lookup failed: {error}"
            )

            return None

        if previous_memory is None:
            return None

        # =====================================================
        # SECOND: VERIFY GRAPH CONNECTION
        # =====================================================

        try:

            current_memory = None

            current_title = f"Chapter {chapter_number}"

            for memory in self.memory_manager.database.all():

                if (
                    memory.category == "Chapter"
                    and
                    memory.title == current_title
                ):

                    memory_project = getattr(
                        memory,
                        "project_id",
                        None
                    )

                    if (
                        memory_project is not None
                        and
                        memory_project != project_name
                    ):
                        continue

                    current_memory = memory
                    break

            # -------------------------------------------------
            # If current chapter does not exist yet, this is
            # normal when generating a brand-new chapter.
            #
            # We still return the previous chapter because
            # ChapterSaveStage will create the new chapter
            # after generation.
            # -------------------------------------------------

            if current_memory is None:
                return previous_memory

            # -------------------------------------------------
            # Check the graph.
            # -------------------------------------------------

            related_ids = (
                self.memory_manager.postgres_graph_store
                .related_memory_ids(
                    current_memory.memory_id
                )
            )

            if previous_memory.memory_id in related_ids:
                return previous_memory

        except Exception as error:

            print(
                f"âš  Chapter graph lookup failed: {error}"
            )

            # -------------------------------------------------
            # Graph failure should NOT destroy continuity.
            # The previous chapter was already found in
            # PostgreSQL memory.
            # -------------------------------------------------

            return previous_memory

        return previous_memory

    # =========================================================
    # STORY THREADS
    # =========================================================

    def _load_story_threads(self):
        """
        Load unresolved story threads for the active project.

        Only threads that are not resolved are included in
        the AI context.
        """

        if not self.story_thread_manager:
            return []

        try:
            threads = self.story_thread_manager.list_threads()

            unresolved = []

            for thread_name in threads:

                thread = self.story_thread_manager.get_thread(
                    thread_name
                )

                if thread is None:
                    continue

                status = (
                    getattr(thread, "status", "Open")
                    or "Open"
                )

                if status.lower() in {
                    "resolved",
                    "closed",
                    "complete",
                    "completed"
                }:
                    continue

                description = (
                    getattr(thread, "description", "")
                    or ""
                )

                developments = (
                    getattr(thread, "developments", [])
                    or []
                )

                parts = [thread.name]

                if description:
                    parts.append(description)

                if developments:
                    parts.append(
                        "Developments: "
                        + "; ".join(developments)
                    )

                unresolved.append(
                    " â€” ".join(parts)
                )

            return unresolved

        except Exception as error:

            print(
                f"âš  Story thread context lookup failed: {error}"
            )

            return []

    # =========================================================
    # PROJECT BIBLE
    # =========================================================

    def _load_project_bible(self):
        if not self.project_bible_manager:
            return {}

        try:
            bible = self.project_bible_manager.get_bible()

            if bible is None:
                return {}

            return {
                "premise": bible.premise,
                "genre": bible.genre,
                "themes": list(bible.themes),
                "tone": list(bible.tone),
                "characters": list(bible.characters),
                "locations": list(bible.locations),
                "timeline_events": list(bible.timeline_events),
                "story_threads": list(bible.story_threads),
                "world_rules": list(bible.world_rules),
                "continuity_rules": list(bible.continuity_rules),
                "style_rules": list(bible.style_rules),
                "key_facts": list(bible.key_facts),
                "notes": list(bible.notes),
                "metadata": dict(bible.metadata),
            }

        except Exception as error:
            print(f"âš  Project Bible context lookup failed: {error}")
            return {}

    # =========================================================
    # BUILD
    # =========================================================

    def build(
        self,
        project_name,
        query=""
    ):

        context = ProjectContext()

        # =====================================================
        # PROJECT
        # =====================================================

        context.project = project_name

        project = self.project_manager.get_project(
            project_name
        )

        if project:
            context.genre = project.genre

        # =====================================================
        # CHAPTER
        # =====================================================

        chapters = (
            self.chapter_manager.list_chapters()
        )

        requested_chapter_number = (
            self._get_requested_chapter_number(
                query
            )
        )

        # -----------------------------------------------------
        # Determine chapter number.
        # -----------------------------------------------------

        if requested_chapter_number is not None:

            chapter_number = requested_chapter_number

        elif chapters:

            chapter_number = max(
                chapters
            )

        else:

            chapter_number = 1

        # -----------------------------------------------------
        # Load current/requested chapter.
        # -----------------------------------------------------

        chapter = (
            self.chapter_manager.get_chapter(
                chapter_number
            )
        )

        if chapter:

            context.chapter = (
                chapter.number
            )

            context.summary = (
                chapter.summary or ""
            )

            context.existing_content = (
                chapter.draft or ""
            )

            context.locations = list(
                chapter.locations
            )

        else:

            # -------------------------------------------------
            # New chapter.
            # -------------------------------------------------

            context.chapter = (
                chapter_number
            )

            context.summary = ""

            context.existing_content = ""

            context.locations = []

        # =====================================================
        # PREVIOUS CHAPTER CONTINUITY
        # =====================================================

        previous_memory = (
            self._get_previous_chapter_memory(
                chapter_number,
                project_name
            )
        )

        if previous_memory:

            # -------------------------------------------------
            # Keep the previous chapter available as a direct
            # continuity memory.
            # -------------------------------------------------

            if not hasattr(
                context,
                "memories"
            ):
                context.memories = []

            previous_content = (
                previous_memory.content
            )

            if previous_content:

                # Put the immediate previous chapter FIRST.
                context.memories.insert(
                    0,
                    previous_content
                )

            print(
                f"âœ“ Previous chapter loaded: "
                f"{previous_memory.title}"
            )

        # =====================================================
        # CHARACTERS
        # =====================================================

        context.characters = (
            self.character_manager.list_characters()
        )

        # =====================================================
        # WORLD
        # =====================================================

        worlds = (
            self.world_builder.list_worlds()
        )

        if worlds:
            context.world = worlds[0]

        # =====================================================
        # PROJECT BIBLE
        # =====================================================

        context.project_bible = self._load_project_bible()

        # =====================================================
        # TIMELINE
        # =====================================================

        context.timeline = [
            event.title
            for event in (
                self.timeline_manager.get_events()
            )
        ]

        # =====================================================
        # STORY THREADS
        # =====================================================

        context.unresolved_threads = (
            self._load_story_threads()
        )

        # =====================================================
        # STYLE
        # =====================================================

        context.style = (
            self.style_guardian.get_style()
        )

        # =====================================================
        # NOTES
        # =====================================================

        notes = (
            self.documentation.get_notes()
        )

        context.notes = [
            note["text"]
            for note in notes
        ]

        # =====================================================
        # MEMORY RETRIEVAL
        # =====================================================

        if (
            self.memory_manager
            and
            query
        ):

            memories = (
                self.memory_manager.retrieve(
                    query,
                    limit=5
                )
            )

            # -------------------------------------------------
            # Add semantic/keyword memories without
            # duplicating the previous chapter.
            # -------------------------------------------------

            existing_memory_contents = set(
                context.memories
                if hasattr(
                    context,
                    "memories"
                )
                else []
            )

            if not hasattr(
                context,
                "memories"
            ):

                context.memories = []

            for memory in memories:

                if (
                    memory.content
                    and
                    memory.content
                    not in existing_memory_contents
                ):

                    context.memories.append(
                        memory.content
                    )

                    existing_memory_contents.add(
                        memory.content
                    )

        # =====================================================
        # RETURN
        # =====================================================

        return context
