from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


class PoetryAssistant:
    """
    AI Poetry Assistant for ELIRA.

    Helps the author:
    - write poems
    - continue poems
    - rewrite poems
    - improve imagery
    - improve rhythm
    - analyze poems
    - develop poetic ideas
    """

    def __init__(
        self,
        ai_manager,
        project_context=None
    ):
        self.ai_manager = ai_manager
        self.project_context = project_context

    # =========================================================
    # WRITE POEM
    # =========================================================

    def write_poem(
        self,
        idea: str,
        style: str = "",
        mood: str = "",
        form: str = "",
        project_context=None
    ) -> str:

        instruction = f"""
Write an original poem based on the following idea:

{idea}

STYLE:
{style}

MOOD:
{mood}

FORM:
{form}

Requirements:

- Create original poetry.
- Use vivid imagery.
- Use meaningful sensory details.
- Avoid generic AI clichÃ©s.
- Match the requested mood.
- Respect the requested poetic form when provided.
- Do not explain the poem.
- Return only the poem.
"""

        return self._generate(
            instruction,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # CONTINUE POEM
    # =========================================================

    def continue_poem(
        self,
        poem: str,
        instruction: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Continue the following poem.

EXISTING POEM:

{poem}

CONTINUATION REQUEST:

{instruction}

Rules:

- Continue naturally from the existing poem.
- Do not repeat existing lines.
- Preserve the emotional direction.
- Preserve the established voice.
- Preserve rhyme or rhythm when appropriate.
- Do not restart the poem.
- Return only NEW poem content.
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # REWRITE POEM
    # =========================================================

    def rewrite_poem(
        self,
        poem: str,
        instruction: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Rewrite the following poem.

ORIGINAL POEM:

{poem}

REVISION REQUEST:

{instruction}

Preserve:

- the central meaning
- emotional intent
- author's voice
- important imagery

Improve where appropriate:

- word choice
- imagery
- rhythm
- flow
- emotional impact
- originality

Do not explain your changes.

Return only the revised poem.
"""

        return self._generate(
            prompt,
            Capability.LINE_EDITING,
            temperature=0.6,
            project_context=project_context
        )

    # =========================================================
    # IMPROVE IMAGERY
    # =========================================================

    def improve_imagery(
        self,
        poem: str,
        project_context=None
    ) -> str:

        prompt = f"""
Improve the imagery of this poem.

POEM:

{poem}

Make the imagery:

- specific
- sensory
- emotionally meaningful
- original
- memorable

Avoid excessive metaphors.

Do not change the core meaning.

Return only the improved poem.
"""

        return self._generate(
            prompt,
            Capability.LINE_EDITING,
            temperature=0.6,
            project_context=project_context
        )

    # =========================================================
    # POETRY CRITIQUE
    # =========================================================

    def critique_poem(
        self,
        poem: str,
        project_context=None
    ) -> str:

        prompt = f"""
Critically analyze the following poem as a professional
poetry editor.

POEM:

{poem}

Analyze:

OVERALL SCORE:
Give a score from 0 to 10.

STRENGTHS:
Identify what works well.

WEAKNESSES:
Identify what weakens the poem.

IMAGERY:
Evaluate imagery and sensory detail.

LANGUAGE:
Evaluate word choice and originality.

RHYTHM:
Evaluate rhythm, line movement, and sound.

EMOTION:
Evaluate emotional depth and authenticity.

STRUCTURE:
Evaluate stanza structure and progression.

VOICE:
Evaluate the uniqueness and consistency of the poetic voice.

ACTIONABLE SUGGESTIONS:
Give specific improvements.

AUTHOR GROWTH:
Identify the most important poetry skill the author
should practice next.

Be honest and constructive.

Do not rewrite the poem.

Return the critique using exactly these headings.
"""

        return self._generate(
            prompt,
            Capability.STYLE_ANALYSIS,
            temperature=0.3,
            project_context=project_context
        )

    # =========================================================
    # POETRY IDEA GENERATOR
    # =========================================================

    def brainstorm(
        self,
        theme: str,
        project_context=None
    ) -> str:

        prompt = f"""
Generate creative poetry ideas around this theme:

{theme}

Provide:

1. Unique poem concepts
2. Emotional directions
3. Possible metaphors
4. Sensory imagery
5. Interesting opening lines
6. Possible endings
7. Unusual perspectives

Avoid generic ideas.

Return a structured brainstorming list.
"""

        return self._generate(
            prompt,
            Capability.BRAINSTORMING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # INTERNAL AI GENERATION
    # =========================================================

    def _generate(
        self,
        prompt: str,
        capability: Capability,
        temperature: float,
        project_context=None
    ) -> str:

        context = (
            project_context
            or self.project_context
        )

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

            context_text = f"""
PROJECT:

{project}

GENRE:

{genre}
"""

        final_prompt = f"""
You are ELIRA, a professional creative writing
assistant helping an author develop their own voice.

{context_text}

IMPORTANT:

- Do not imitate a living author's exact style.
- Do not produce generic AI poetry.
- Preserve the author's requested intent.
- Prefer specific imagery over generic descriptions.
- Prefer concrete sensory details.
- Avoid unnecessary clichÃ©s.
- Do not explain your creative decisions unless
  explicitly requested.

TASK:

{prompt}
"""

        request = AIRequest(
            user_prompt=final_prompt,
            capability=capability,
            temperature=temperature,
            max_tokens=2048
        )

        response = self.ai_manager.generate(
            request
        )

        if not response.success:

            raise RuntimeError(
                response.error
                or "Poetry AI generation failed."
            )

        return response.content.strip()