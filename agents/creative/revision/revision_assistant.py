from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


class RevisionAssistant:
    """
    AI-powered manuscript revision assistant.

    Improves existing writing while preserving:
    - author's voice
    - POV
    - tense
    - characters
    - world
    - story events
    """

    def __init__(
        self,
        ai_manager,
        project_context=None
    ):
        self.ai_manager = ai_manager
        self.project_context = project_context

    # =========================================================
    # GENERAL REVISION
    # =========================================================

    def revise(
        self,
        text: str,
        instruction: str,
        project_context=None
    ) -> str:

        if not text or not text.strip():
            raise ValueError(
                "No text was provided for revision."
            )

        context = (
            project_context
            or self.project_context
        )

        prompt = self._build_revision_prompt(
            text,
            instruction,
            context
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.LINE_EDITING,
            temperature=0.3,
            max_tokens=4096
        )

        response = self.ai_manager.generate(
            request
        )

        if not response.success:
            raise RuntimeError(
                response.error
                or "AI revision failed."
            )

        return response.content.strip()

    # =========================================================
    # IMPROVE PROSE
    # =========================================================

    def improve_prose(
        self,
        text: str,
        project_context=None
    ) -> str:

        return self.revise(
            text=text,
            instruction="""
Improve the prose of this passage.

Fix:
- weak wording
- unnecessary filter words
- repetitive sentence structures
- unnecessary clichÃ©s
- awkward sentences
- poor sentence rhythm
- unnecessary repetition

Preserve:
- the author's voice
- the original meaning
- POV
- tense
- characters
- world
- story events

Do not make the writing sound generic or artificially literary.
""",
            project_context=project_context
        )

    # =========================================================
    # IMPROVE PACING
    # =========================================================

    def improve_pacing(
        self,
        text: str,
        project_context=None
    ) -> str:

        return self.revise(
            text=text,
            instruction="""
Improve the pacing of this passage.

Remove unnecessary repetition and redundant beats.

Use:
- shorter sentences during intense action
- longer sentences during slower reflection
- stronger transitions
- deliberate pauses where tension needs to build

Do not remove important story events.

Preserve the author's voice, POV, tense, characters,
world, and emotional intent.
""",
            project_context=project_context
        )

    # =========================================================
    # IMPROVE CHARACTERIZATION
    # =========================================================

    def improve_characterization(
        self,
        text: str,
        project_context=None
    ) -> str:

        return self.revise(
            text=text,
            instruction="""
Strengthen characterization through:

- choices
- actions
- thoughts
- reactions
- motivations
- relationships
- natural dialogue

Make characters feel like active participants.

Do not change established character identities.
Do not invent major plot events.

Preserve the author's voice, POV, tense,
world, and original story.
""",
            project_context=project_context
        )

    # =========================================================
    # IMPROVE DIALOGUE
    # =========================================================

    def improve_dialogue(
        self,
        text: str,
        project_context=None
    ) -> str:

        return self.revise(
            text=text,
            instruction="""
Improve dialogue where appropriate.

Dialogue should:
- sound natural
- reveal character
- create tension
- communicate important information
- fit the situation

Do not add unnecessary dialogue.

Preserve the author's voice and story.
""",
            project_context=project_context
        )

    # =========================================================
    # REVISE USING CRITIQUE
    # =========================================================

    def revise_from_critique(
        self,
        text: str,
        critique,
        project_context=None
    ) -> str:

        if not text or not text.strip():
            raise ValueError(
                "No manuscript text was provided."
            )

        instruction = (
            self._build_critique_instruction(
                critique
            )
        )

        return self.revise(
            text=text,
            instruction=instruction,
            project_context=project_context
        )

    # =========================================================
    # BUILD CRITIQUE INSTRUCTION
    # =========================================================

    def _build_critique_instruction(
        self,
        critique
    ) -> str:

        weaknesses = getattr(
            critique,
            "weaknesses",
            []
        )

        suggestions = getattr(
            critique,
            "suggestions",
            []
        )

        pacing = getattr(
            critique,
            "pacing",
            ""
        )

        character = getattr(
            critique,
            "character",
            ""
        )

        dialogue = getattr(
            critique,
            "dialogue",
            ""
        )

        prose = getattr(
            critique,
            "prose",
            ""
        )

        world_building = getattr(
            critique,
            "world_building",
            ""
        )

        consistency = getattr(
            critique,
            "consistency",
            ""
        )

        sections = []

        if weaknesses:
            sections.append(
                "WEAKNESSES:\n"
                + "\n".join(
                    "- " + str(item)
                    for item in weaknesses
                )
            )

        if suggestions:
            sections.append(
                "ACTIONABLE SUGGESTIONS:\n"
                + "\n".join(
                    "- " + str(item)
                    for item in suggestions
                )
            )

        if pacing:
            sections.append(
                "PACING:\n"
                + pacing
            )

        if character:
            sections.append(
                "CHARACTER:\n"
                + character
            )

        if dialogue:
            sections.append(
                "DIALOGUE:\n"
                + dialogue
            )

        if prose:
            sections.append(
                "PROSE:\n"
                + prose
            )

        if world_building:
            sections.append(
                "WORLD-BUILDING:\n"
                + world_building
            )

        if consistency:
            sections.append(
                "CONSISTENCY:\n"
                + consistency
            )

        critique_text = "\n\n".join(
            sections
        )

        return f"""
Use the following editorial critique to revise
the manuscript passage.

EDITORIAL CRITIQUE:

{critique_text}

REVISION RULES:

1. Preserve the author's original voice.

2. Preserve the original story events.

3. Preserve established characters.

4. Preserve established world-building.

5. Preserve POV exactly.

6. Preserve tense exactly.

7. Do not change first person to third person.

8. Do not change past tense to present tense.

9. Do not invent major plot events.

10. Do not remove important story information.

11. Fix the weaknesses identified by the critic.

12. Apply the actionable suggestions.

13. Remove accidental duplicate passages.

14. Break up problematic run-on sentences.

15. Reduce unnecessary filter words.

16. Remove repetitive emotional beats.

17. Replace generic clichÃ©s when appropriate.

18. Improve character agency without changing
    the story.

19. Add dialogue only when it naturally belongs.

20. Preserve the emotional intent of the scene.

21. Do not make the prose sound like generic AI writing.

22. Do not explain your changes.

23. Return ONLY the revised manuscript passage.
"""

    # =========================================================
    # BUILD REVISION PROMPT
    # =========================================================

    def _build_revision_prompt(
        self,
        text: str,
        instruction: str,
        context
    ) -> str:

        context_text = ""

        if context is not None:

            project = getattr(
                context,
                "project",
                ""
            )

            genre = getattr(
                context,
                "genre",
                ""
            )

            style = getattr(
                context,
                "style",
                {}
            )

            if not isinstance(
                style,
                dict
            ):
                style = {}

            context_text = f"""
PROJECT:
{project}

GENRE:
{genre}

POV:
{style.get("pov", "")}

TENSE:
{style.get("tense", "")}

TONE:
{style.get("tone", "")}
"""

        return f"""
You are ELIRA, an AI Creative Director
and professional manuscript editor.

Your job is to help the author improve their writing
without replacing the author's unique voice.

{context_text}

REVISION REQUEST:

{instruction}

IMPORTANT:

- Preserve the author's voice.
- Preserve the author's meaning.
- Preserve story continuity.
- Preserve characters.
- Preserve world-building.
- Preserve POV.
- Preserve tense.
- Do not invent major events.
- Do not remove important events.
- Do not over-write the prose.
- Avoid generic AI language.
- Avoid unnecessary adjectives.
- Avoid unnecessary metaphors.
- Keep the writing natural.
- Keep the emotional intent intact.
- Return only the revised manuscript.

ORIGINAL MANUSCRIPT:

{text}

END MANUSCRIPT.
"""