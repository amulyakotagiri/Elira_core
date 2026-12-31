import json
import os

from author_growth.growth_profile import GrowthProfile
from creative_memory.memory import Memory


class GrowthManager:
    """
    Connects ELIRA's writing critiques with the
    author's long-term growth profile and memory system.

    The growth profile is persisted to disk so it
    survives Python restarts.
    """

    def __init__(
        self,
        memory_manager,
        profile_path="data/memory/author_growth.json"
    ):
        self.memory_manager = memory_manager

        self.profile_path = profile_path

        os.makedirs(
            os.path.dirname(self.profile_path),
            exist_ok=True
        )

        self.profile = self._load_profile()

    # =========================================================
    # LOAD PROFILE
    # =========================================================

    def _load_profile(self):
        """
        Load the author growth profile from JSON.
        """

        if not os.path.exists(
            self.profile_path
        ):
            return GrowthProfile()

        try:

            with open(
                self.profile_path,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            profile = GrowthProfile(
                author_name=data.get(
                    "author_name",
                    ""
                )
            )

            profile.strengths = list(
                data.get(
                    "strengths",
                    []
                )
            )

            profile.weaknesses = list(
                data.get(
                    "weaknesses",
                    []
                )
            )

            profile.recurring_issues = list(
                data.get(
                    "recurring_issues",
                    []
                )
            )

            profile.priorities = list(
                data.get(
                    "priorities",
                    []
                )
            )

            profile.exercises = list(
                data.get(
                    "exercises",
                    []
                )
            )

            profile.scores = dict(
                data.get(
                    "scores",
                    {}
                )
            )

            profile.critique_count = int(
                data.get(
                    "critique_count",
                    0
                )
            )

            return profile

        except (
            OSError,
            ValueError,
            TypeError,
            json.JSONDecodeError
        ):

            print(
                "Warning: Could not load author growth profile."
            )

            return GrowthProfile()

    # =========================================================
    # SAVE PROFILE
    # =========================================================

    def _save_profile(self):
        """
        Persist the complete author growth profile.
        """

        data = self.profile.summary()

        temporary_path = (
            self.profile_path + ".tmp"
        )

        with open(
            temporary_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        os.replace(
            temporary_path,
            self.profile_path
        )

    # =========================================================
    # PROCESS CRITIQUE
    # =========================================================

    def process_critique(
        self,
        critique,
        chapter_number=None
    ):
        """
        Convert a WritingCritique into author-growth data
        and persist important patterns into ELIRA memory.
        """

        self.profile.record_critique()

        # -----------------------------------------------------
        # SCORE
        # -----------------------------------------------------

        self.profile.set_score(
            "overall",
            critique.overall_score
        )

        # -----------------------------------------------------
        # STRENGTHS
        # -----------------------------------------------------

        for strength in critique.strengths:

            self.profile.add_strength(
                strength
            )

        # -----------------------------------------------------
        # WEAKNESSES
        # -----------------------------------------------------

        for weakness in critique.weaknesses:

            self.profile.add_weakness(
                weakness
            )

            self.profile.add_recurring_issue(
                weakness
            )

            self._save_memory(
                category="Author Growth",
                title="Writing Weakness",
                content=weakness,
                importance=8,
                tags=[
                    "author-growth",
                    "weakness",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # PACING
        # -----------------------------------------------------

        if critique.pacing:

            self.profile.add_recurring_issue(
                critique.pacing
            )

            self._save_memory(
                category="Author Growth",
                title="Pacing Feedback",
                content=critique.pacing,
                importance=7,
                tags=[
                    "author-growth",
                    "pacing",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # CHARACTER
        # -----------------------------------------------------

        if critique.character:

            self._save_memory(
                category="Author Growth",
                title="Character Feedback",
                content=critique.character,
                importance=7,
                tags=[
                    "author-growth",
                    "character",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # DIALOGUE
        # -----------------------------------------------------

        if critique.dialogue:

            self._save_memory(
                category="Author Growth",
                title="Dialogue Feedback",
                content=critique.dialogue,
                importance=7,
                tags=[
                    "author-growth",
                    "dialogue",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # PROSE
        # -----------------------------------------------------

        if critique.prose:

            self._save_memory(
                category="Author Growth",
                title="Prose Feedback",
                content=critique.prose,
                importance=7,
                tags=[
                    "author-growth",
                    "prose",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # WORLD BUILDING
        # -----------------------------------------------------

        if critique.world_building:

            self._save_memory(
                category="Author Growth",
                title="World-Building Feedback",
                content=critique.world_building,
                importance=6,
                tags=[
                    "author-growth",
                    "world-building",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # CONSISTENCY
        # -----------------------------------------------------

        if critique.consistency:

            self._save_memory(
                category="Author Growth",
                title="Consistency Feedback",
                content=critique.consistency,
                importance=8,
                tags=[
                    "author-growth",
                    "consistency",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # ACTIONABLE SUGGESTIONS
        # -----------------------------------------------------

        for suggestion in critique.suggestions:

            self.profile.add_priority(
                suggestion
            )

            self.profile.add_exercise(
                suggestion
            )

            self._save_memory(
                category="Author Growth",
                title="Writing Improvement",
                content=suggestion,
                importance=8,
                tags=[
                    "author-growth",
                    "improvement",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # AUTHOR GROWTH
        # -----------------------------------------------------

        if critique.author_growth:

            self._save_memory(
                category="Author Growth",
                title="Author Growth",
                content=critique.author_growth,
                importance=9,
                tags=[
                    "author-growth",
                    "long-term",
                    "writing"
                ],
                chapter_number=chapter_number
            )

        # -----------------------------------------------------
        # SAVE PROFILE
        # -----------------------------------------------------

        self._save_profile()

        return self.profile

    # =========================================================
    # SAVE MEMORY
    # =========================================================

    def _save_memory(
        self,
        category,
        title,
        content,
        importance,
        tags,
        chapter_number=None
    ):
        """
        Save an author-growth observation into
        ELIRA's persistent memory.
        """

        metadata = {
            "type": "author_growth"
        }

        if chapter_number is not None:

            metadata["chapter"] = (
                chapter_number
            )

        memory = Memory(
            category=category,
            title=title,
            content=content,
            source="Writing Critic",
            importance=importance,
            tags=tags,
            metadata=metadata
        )

        self.memory_manager.add_long(
            memory
        )

        return memory

    # =========================================================
    # PROFILE
    # =========================================================

    def get_profile(self):

        return self.profile

    # =========================================================
    # SUMMARY
    # =========================================================

    def summary(self):

        return self.profile.summary()
