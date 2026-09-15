from dataclasses import dataclass, field

from ai.manager.ai_manager import AIManager
from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest


@dataclass
class RevisionPlan:

    priorities: list[str] = field(
        default_factory=list
    )

    problems: list[str] = field(
        default_factory=list
    )

    actions: list[str] = field(
        default_factory=list
    )

    dialogue_changes: list[str] = field(
        default_factory=list
    )

    character_changes: list[str] = field(
        default_factory=list
    )

    prose_changes: list[str] = field(
        default_factory=list
    )

    pacing_changes: list[str] = field(
        default_factory=list
    )

    success: bool = False


class RevisionPlanner:

    """
    Creates a controlled revision plan from a
    WritingCritique.

    This class does NOT rewrite the manuscript.
    """

    def __init__(
        self,
        ai_manager=None,
        project_context=""
    ):

        self.ai_manager = (
            ai_manager
            or AIManager()
        )

        self.project_context = (
            project_context
            or ""
        )

    # =========================================================
    # BUILD PROMPT
    # =========================================================

    def _build_prompt(
        self,
        chapter,
        critique
    ):

        chapter_number = getattr(
            chapter,
            "number",
            ""
        )

        chapter_title = getattr(
            chapter,
            "title",
            f"Chapter {chapter_number}"
        )

        weaknesses = "\n".join(
            f"- {x}"
            for x in critique.weaknesses
        )

        suggestions = "\n".join(
            f"- {x}"
            for x in critique.suggestions
        )

        prompt = f"""
You are ELIRA's professional developmental editor.

Create a REVISION PLAN for an existing manuscript chapter.

Do NOT rewrite the chapter.

Do NOT produce manuscript prose.

Do NOT create new scenes.

Do NOT summarize the story.

The purpose is to tell a later editing system
exactly what should be changed.

CHAPTER:

Chapter {chapter_number}: {chapter_title}

CRITIQUE WEAKNESSES:

{weaknesses}

CRITIQUE SUGGESTIONS:

{suggestions}

PACING:

{critique.pacing}

CHARACTER:

{critique.character}

DIALOGUE:

{critique.dialogue}

PROSE:

{critique.prose}

WORLD-BUILDING:

{critique.world_building}

CONSISTENCY:

{critique.consistency}

AUTHOR GROWTH:

{critique.author_growth}

Return ONLY this structure:

PRIORITIES
1. ...
2. ...
3. ...

PROBLEMS
1. ...
2. ...
3. ...

ACTIONS
1. ...
2. ...
3. ...

DIALOGUE
1. ...
2. ...

CHARACTER
1. ...
2. ...

PROSE
1. ...
2. ...

PACING
1. ...
2. ...

Rules:

- Focus on editing the existing manuscript.
- Do not invent major plot events.
- Do not remove important scenes.
- Do not change POV.
- Do not change character identities.
- Do not change chronology.
- Do not expand the manuscript.
"""

        return prompt.strip()

    # =========================================================
    # PARSE RESPONSE
    # =========================================================

    def _parse_response(
        self,
        response
    ):

        plan = RevisionPlan()

        if not response:
            return plan

        text = str(
            response
        ).strip()

        sections = {
            "PRIORITIES": "priorities",
            "PROBLEMS": "problems",
            "ACTIONS": "actions",
            "DIALOGUE": "dialogue_changes",
            "CHARACTER": "character_changes",
            "PROSE": "prose_changes",
            "PACING": "pacing_changes"
        }

        current = None

        for raw_line in text.splitlines():

            line = raw_line.strip()

            if not line:
                continue

            clean = (
                line
                .replace("**", "")
                .replace("##", "")
                .replace("#", "")
                .strip()
                .rstrip(":")
            )

            upper = clean.upper()

            if upper in sections:

                current = sections[
                    upper
                ]

                continue

            if current is None:
                continue

            if line.startswith("-"):

                item = line[
                    1:
                ].strip()

            else:

                import re

                item = re.sub(
                    r"^\d+[\.\):]\s*",
                    "",
                    line
                )

            if item:

                getattr(
                    plan,
                    current
                ).append(
                    item
                )

        plan.success = any(
            [
                plan.priorities,
                plan.problems,
                plan.actions,
                plan.dialogue_changes,
                plan.character_changes,
                plan.prose_changes,
                plan.pacing_changes
            ]
        )

        return plan

    # =========================================================
    # CREATE PLAN
    # =========================================================

    def create_plan(
        self,
        chapter,
        critique
    ):

        if critique is None:

            return RevisionPlan(
                success=False
            )

        prompt = self._build_prompt(
            chapter,
            critique
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.DEVELOPMENTAL_EDITING,
            temperature=0.2,
            max_tokens=3000
        )

        response = self.ai_manager.generate(
            request
        )

        if response is None:

            return RevisionPlan(
                success=False
            )

        content = getattr(
            response,
            "content",
            ""
        )

        return self._parse_response(
            content
        )
