from collections import Counter
from typing import Iterable, Optional

from author_growth.growth_profile import GrowthProfile


class GrowthAnalyzer:
    """
    Analyzes critique results and updates the author's
    long-term creative growth profile.
    """

    def __init__(
        self,
        profile: Optional[GrowthProfile] = None
    ):
        self.profile = (
            profile
            if profile is not None
            else GrowthProfile()
        )

    # =========================================================
    # ANALYZE CRITIQUE
    # =========================================================

    def analyze_critique(
        self,
        critique,
        category: str = "Writing"
    ) -> GrowthProfile:

        if critique is None:
            return self.profile

        self.profile.record_critique()

        # -----------------------------------------------------
        # SCORE
        # -----------------------------------------------------

        score = getattr(
            critique,
            "overall_score",
            None
        )

        if score is not None:

            self.profile.set_score(
                category,
                score
            )

        # -----------------------------------------------------
        # STRENGTHS
        # -----------------------------------------------------

        strengths = getattr(
            critique,
            "strengths",
            []
        )

        for strength in self._clean_items(
            strengths
        ):

            self.profile.add_strength(
                strength
            )

        # -----------------------------------------------------
        # WEAKNESSES
        # -----------------------------------------------------

        weaknesses = getattr(
            critique,
            "weaknesses",
            []
        )

        for weakness in self._clean_items(
            weaknesses
        ):

            self.profile.add_weakness(
                weakness
            )

            self.profile.add_recurring_issue(
                self._normalize_issue(
                    weakness
                )
            )

        # -----------------------------------------------------
        # SUGGESTIONS
        # -----------------------------------------------------

        suggestions = getattr(
            critique,
            "suggestions",
            []
        )

        for suggestion in self._clean_items(
            suggestions
        ):

            self.profile.add_priority(
                suggestion
            )

        # -----------------------------------------------------
        # AUTHOR GROWTH
        # -----------------------------------------------------

        author_growth = getattr(
            critique,
            "author_growth",
            ""
        )

        if author_growth:

            self.profile.add_priority(
                author_growth
            )

        # -----------------------------------------------------
        # AUTOMATIC EXERCISES
        # -----------------------------------------------------

        self._generate_exercises()

        return self.profile

    # =========================================================
    # ANALYZE MULTIPLE CRITIQUES
    # =========================================================

    def analyze_multiple(
        self,
        critiques: Iterable,
        category: str = "Writing"
    ) -> GrowthProfile:

        for critique in critiques:

            self.analyze_critique(
                critique,
                category
            )

        return self.profile

    # =========================================================
    # ADD EXTERNAL ISSUE
    # =========================================================

    def add_issue(
        self,
        issue: str
    ) -> None:

        if not issue:
            return

        normalized = self._normalize_issue(
            issue
        )

        self.profile.add_recurring_issue(
            normalized
        )

        self.profile.add_weakness(
            issue
        )

        self._generate_exercises()

    # =========================================================
    # NORMALIZE ISSUE
    # =========================================================

    def _normalize_issue(
        self,
        issue: str
    ) -> str:

        text = issue.strip()

        if not text:
            return ""

        lower = text.lower()

        # -----------------------------------------------------
        # COMMON ELIRA WRITING ISSUES
        # -----------------------------------------------------

        if (
            "filter" in lower
            or "i could hear" in lower
            or "i could feel" in lower
            or "i noticed" in lower
            or "i knew" in lower
        ):

            return "Filter words and narrative distance"

        if (
            "run-on" in lower
            or "sentence structure" in lower
            or "sentence rhythm" in lower
        ):

            return "Sentence rhythm and run-on sentences"

        if (
            "clich" in lower
            or "generic" in lower
            or "overused" in lower
        ):

            return "Overused and generic imagery"

        if (
            "dialogue" in lower
            and (
                "no" in lower
                or "weak" in lower
            )
        ):

            return "Dialogue and character interaction"

        if (
            "agency" in lower
            or "passive character" in lower
        ):

            return "Character agency"

        if (
            "sensory" in lower
            or "sensory detail" in lower
        ):

            return "Original sensory imagery"

        if (
            "metaphor" in lower
            or "metaphors" in lower
        ):

            return "Original metaphor development"

        if (
            "repetition" in lower
            or "repetitive" in lower
            or "duplication" in lower
        ):

            return "Repetition and duplicate material"

        if (
            "world-building" in lower
            or "world building" in lower
        ):

            return "Specific world-building"

        if (
            "emotion" in lower
            or "emotional" in lower
        ):

            return "Emotional depth and specificity"

        if (
            "rhythm" in lower
            or "syllable" in lower
        ):

            return "Rhythm and musicality"

        if (
            "rhyme" in lower
        ):

            return "Natural rhyme development"

        if (
            "hook" in lower
        ):

            return "Hook development"

        return text

    # =========================================================
    # GENERATE EXERCISES
    # =========================================================

    def _generate_exercises(self) -> None:

        issue_text = " ".join(
            self.profile.recurring_issues
        ).lower()

        priority_text = " ".join(
            self.profile.priorities
        ).lower()

        combined = (
            issue_text
            + " "
            + priority_text
        )

        # -----------------------------------------------------
        # FILTER WORDS
        # -----------------------------------------------------

        if (
            "filter words" in combined
            or "narrative distance" in combined
        ):

            self.profile.add_exercise(
                "Rewrite a 200-word scene without using "
                "filter phrases such as 'I felt', "
                "'I noticed', 'I could hear', or 'I knew'."
            )

        # -----------------------------------------------------
        # METAPHORS
        # -----------------------------------------------------

        if (
            "metaphor" in combined
            or "generic imagery" in combined
        ):

            self.profile.add_exercise(
                "Create 10 original metaphors for fear, "
                "grief, hope, or anger using physical "
                "objects instead of common clichÃ©s."
            )

        # -----------------------------------------------------
        # SENSORY IMAGERY
        # -----------------------------------------------------

        if (
            "sensory" in combined
            or "imagery" in combined
        ):

            self.profile.add_exercise(
                "Describe one location using all five "
                "senses without using the words "
                "'beautiful', 'dark', 'cold', or 'ancient'."
            )

        # -----------------------------------------------------
        # SENTENCE RHYTHM
        # -----------------------------------------------------

        if (
            "sentence rhythm" in combined
            or "run-on" in combined
        ):

            self.profile.add_exercise(
                "Write a 150-word action scene using "
                "a deliberate mixture of short, medium, "
                "and long sentences."
            )

        # -----------------------------------------------------
        # CHARACTER AGENCY
        # -----------------------------------------------------

        if (
            "character agency" in combined
            or "dialogue" in combined
        ):

            self.profile.add_exercise(
                "Write a two-character scene in which "
                "both characters make at least one "
                "important decision that changes the scene."
            )

        # -----------------------------------------------------
        # WORLD BUILDING
        # -----------------------------------------------------

        if "world-building" in combined:

            self.profile.add_exercise(
                "Create one piece of fictional history "
                "and show it through a physical object "
                "rather than explaining it directly."
            )

        # -----------------------------------------------------
        # RHYME
        # -----------------------------------------------------

        if "rhyme" in combined:

            self.profile.add_exercise(
                "Write eight song lines using natural "
                "slant rhymes without forcing end rhymes."
            )

        # -----------------------------------------------------
        # HOOK
        # -----------------------------------------------------

        if "hook" in combined:

            self.profile.add_exercise(
                "Write five different hooks for the "
                "same song concept using five different "
                "emotional angles."
            )

        # -----------------------------------------------------
        # DEFAULT
        # -----------------------------------------------------

        if not self.profile.exercises:

            self.profile.add_exercise(
                "Write a 300-word scene focused on "
                "specific sensory details, character "
                "choices, and emotional subtext."
            )

    # =========================================================
    # CLEAN ITEMS
    # =========================================================

    def _clean_items(
        self,
        items
    ):

        if items is None:
            return []

        if isinstance(
            items,
            str
        ):

            items = [
                items
            ]

        cleaned = []

        for item in items:

            if item is None:
                continue

            text = str(
                item
            ).strip()

            if text:
                cleaned.append(
                    text
                )

        return cleaned

    # =========================================================
    # FIND MOST IMPORTANT ISSUES
    # =========================================================

    def top_issues(
        self,
        limit: int = 5
    ):

        issues = self.profile.recurring_issues

        if not issues:
            return []

        counter = Counter(
            self._normalize_issue(
                issue
            )
            for issue in issues
        )

        return [
            issue
            for issue, _ in counter.most_common(
                limit
            )
        ]

    # =========================================================
    # BUILD REPORT DATA
    # =========================================================

    def report(self) -> dict:

        return {
            "profile": self.profile.summary(),
            "top_issues": self.top_issues(),
            "critique_count": (
                self.profile.critique_count
            )
        }