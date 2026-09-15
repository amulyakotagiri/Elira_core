from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class GrowthProfile:
    """
    Stores the author's long-term creative growth profile.
    """

    author_name: str = ""

    strengths: List[str] = field(
        default_factory=list
    )

    weaknesses: List[str] = field(
        default_factory=list
    )

    recurring_issues: List[str] = field(
        default_factory=list
    )

    priorities: List[str] = field(
        default_factory=list
    )

    exercises: List[str] = field(
        default_factory=list
    )

    scores: Dict[str, float] = field(
        default_factory=dict
    )

    critique_count: int = 0

    # =========================================================
    # ADD STRENGTH
    # =========================================================

    def add_strength(
        self,
        strength: str
    ) -> None:

        strength = strength.strip()

        if not strength:
            return

        if strength not in self.strengths:

            self.strengths.append(
                strength
            )

    # =========================================================
    # ADD WEAKNESS
    # =========================================================

    def add_weakness(
        self,
        weakness: str
    ) -> None:

        weakness = weakness.strip()

        if not weakness:
            return

        if weakness not in self.weaknesses:

            self.weaknesses.append(
                weakness
            )

    # =========================================================
    # ADD RECURRING ISSUE
    # =========================================================

    def add_recurring_issue(
        self,
        issue: str
    ) -> None:

        issue = issue.strip()

        if not issue:
            return

        if issue not in self.recurring_issues:

            self.recurring_issues.append(
                issue
            )

    # =========================================================
    # ADD PRIORITY
    # =========================================================

    def add_priority(
        self,
        priority: str
    ) -> None:

        priority = priority.strip()

        if not priority:
            return

        if priority not in self.priorities:

            self.priorities.append(
                priority
            )

    # =========================================================
    # ADD EXERCISE
    # =========================================================

    def add_exercise(
        self,
        exercise: str
    ) -> None:

        exercise = exercise.strip()

        if not exercise:
            return

        if exercise not in self.exercises:

            self.exercises.append(
                exercise
            )

    # =========================================================
    # SET SCORE
    # =========================================================

    def set_score(
        self,
        category: str,
        score: float
    ) -> None:

        category = category.strip()

        if not category:
            return

        try:
            score = float(score)
        except (TypeError, ValueError):
            return

        score = max(
            0.0,
            min(10.0, score)
        )

        self.scores[category] = score

    # =========================================================
    # INCREMENT CRITIQUE COUNT
    # =========================================================

    def record_critique(self) -> None:

        self.critique_count += 1

    # =========================================================
    # SUMMARY
    # =========================================================

    def summary(self) -> dict:

        return {
            "author_name": self.author_name,
            "strengths": list(self.strengths),
            "weaknesses": list(self.weaknesses),
            "recurring_issues": list(
                self.recurring_issues
            ),
            "priorities": list(
                self.priorities
            ),
            "exercises": list(
                self.exercises
            ),
            "scores": dict(self.scores),
            "critique_count": self.critique_count
        }