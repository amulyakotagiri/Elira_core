from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


class SongwritingAssistant:
    """
    ELIRA AI Songwriting Assistant.

    Helps the author/songwriter:
    - create songs
    - create individual song sections
    - continue lyrics
    - rewrite lyrics
    - improve hooks
    - brainstorm song ideas
    - critique songs
    - develop songwriting skills
    """

    def __init__(
        self,
        ai_manager,
        project_context=None
    ):
        self.ai_manager = ai_manager
        self.project_context = project_context

    # =========================================================
    # WRITE COMPLETE SONG
    # =========================================================

    def write_song(
        self,
        concept: str,
        genre: str = "",
        mood: str = "",
        theme: str = "",
        structure: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write an original song based on the following concept.

CONCEPT:
{concept}

GENRE:
{genre}

MOOD:
{mood}

THEME:
{theme}

STRUCTURE:
{structure}

Create a complete original song.

Use this structure when appropriate:

[Verse 1]

[Pre-Chorus]

[Chorus]

[Verse 2]

[Pre-Chorus]

[Chorus]

[Bridge]

[Final Chorus]

[Outro]

Requirements:

- Write original lyrics.
- Make the chorus memorable.
- Give the song a clear emotional progression.
- Keep the lyrics connected to the central concept.
- Avoid generic AI songwriting clichÃ©s.
- Use concrete imagery where appropriate.
- Do not explain your creative decisions.
- Return only the lyrics.
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # WRITE VERSE
    # =========================================================

    def write_verse(
        self,
        concept: str,
        verse_number: int = 1,
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write Verse {verse_number} of an original song.

CONCEPT:
{concept}

MOOD:
{mood}

Requirements:

- Establish or develop the story.
- Use vivid imagery.
- Avoid repeating the chorus idea too early.
- Create natural lyrical rhythm.
- Make the verse singable.
- Return only the verse.

Format:

[Verse {verse_number}]
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # WRITE PRE-CHORUS
    # =========================================================

    def write_pre_chorus(
        self,
        concept: str,
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write an original pre-chorus for a song.

CONCEPT:
{concept}

MOOD:
{mood}

The pre-chorus should:

- Build emotional tension.
- Transition naturally toward the chorus.
- Increase anticipation.
- Avoid simply repeating the verse.
- Lead naturally into a memorable hook.

Return only the pre-chorus.

Format:

[Pre-Chorus]
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # WRITE CHORUS
    # =========================================================

    def write_chorus(
        self,
        concept: str,
        hook: str = "",
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write an original song chorus.

CONCEPT:
{concept}

HOOK:
{hook}

MOOD:
{mood}

Requirements:

- The chorus must contain the emotional core of the song.
- Make the central hook memorable.
- Use natural repetition.
- Keep the wording singable.
- Avoid generic phrases.
- Make the chorus emotionally stronger than the verses.

Return only the chorus.

Format:

[Chorus]
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.85,
            project_context=project_context
        )

    # =========================================================
    # WRITE BRIDGE
    # =========================================================

    def write_bridge(
        self,
        song_context: str,
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write an original bridge for a song.

SONG CONTEXT:
{song_context}

MOOD:
{mood}

The bridge should:

- Introduce a new emotional perspective.
- Avoid simply repeating the verses.
- Create contrast.
- Build toward the final chorus.
- Feel necessary to the song.

Return only the bridge.

Format:

[Bridge]
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # WRITE OUTRO
    # =========================================================

    def write_outro(
        self,
        song_context: str,
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Write an original outro for a song.

SONG CONTEXT:
{song_context}

MOOD:
{mood}

The outro should:

- Give the song a satisfying emotional ending.
- Avoid introducing unrelated ideas.
- Echo the central theme when appropriate.
- Leave the listener with a memorable final image.

Return only the outro.

Format:

[Outro]
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.75,
            project_context=project_context
        )

    # =========================================================
    # CONTINUE LYRICS
    # =========================================================

    def continue_lyrics(
        self,
        lyrics: str,
        instruction: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Continue the following song lyrics.

EXISTING LYRICS:

{lyrics}

CONTINUATION REQUEST:

{instruction}

Rules:

- Continue naturally from the existing lyrics.
- Do not repeat existing lines.
- Preserve the emotional direction.
- Preserve the established lyrical voice.
- Maintain the existing rhyme/rhythm pattern when appropriate.
- Do not restart the song.
- Return only NEW lyrics.
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.8,
            project_context=project_context
        )

    # =========================================================
    # REWRITE LYRICS
    # =========================================================

    def rewrite_lyrics(
        self,
        lyrics: str,
        instruction: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Rewrite the following song lyrics.

ORIGINAL LYRICS:

{lyrics}

REVISION REQUEST:

{instruction}

Preserve:

- the central meaning
- emotional intent
- important imagery
- the author's voice

Improve where appropriate:

- word choice
- lyrical rhythm
- rhyme
- imagery
- emotional impact
- originality
- singability

Do not explain your changes.

Return only the revised lyrics.
"""

        return self._generate(
            prompt,
            Capability.LINE_EDITING,
            temperature=0.65,
            project_context=project_context
        )

    # =========================================================
    # IMPROVE HOOK
    # =========================================================

    def improve_hook(
        self,
        hook: str,
        concept: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Improve the following song hook.

CURRENT HOOK:

{hook}

SONG CONCEPT:

{concept}

Generate several stronger alternatives.

Focus on:

- memorability
- emotional impact
- originality
- singability
- concise wording
- strong imagery

Do not copy existing songs.

Return 5 alternative hooks.

Format:

1.
2.
3.
4.
5.
"""

        return self._generate(
            prompt,
            Capability.CREATIVE_WRITING,
            temperature=0.85,
            project_context=project_context
        )

    # =========================================================
    # SONG BRAINSTORMING
    # =========================================================

    def brainstorm(
        self,
        theme: str,
        genre: str = "",
        mood: str = "",
        project_context=None
    ) -> str:

        prompt = f"""
Brainstorm original songwriting ideas.

THEME:
{theme}

GENRE:
{genre}

MOOD:
{mood}

Provide:

1. Song concepts
2. Possible titles
3. Emotional directions
4. Chorus ideas
5. Hook ideas
6. Verse concepts
7. Bridge ideas
8. Strong imagery
9. Possible narrative perspectives
10. Interesting lyrical contrasts

Avoid generic songwriting ideas.

Return a structured brainstorming list.
"""

        return self._generate(
            prompt,
            Capability.BRAINSTORMING,
            temperature=0.85,
            project_context=project_context
        )

    # =========================================================
    # SONG CRITIQUE
    # =========================================================

    def critique_song(
        self,
        lyrics: str,
        project_context=None
    ) -> str:

        prompt = f"""
Critically analyze the following song lyrics as a
professional songwriter and lyric editor.

SONG:

{lyrics}

Evaluate:

OVERALL SCORE:
Give a score from 0 to 10.

STRENGTHS:
What works well?

WEAKNESSES:
What weakens the song?

HOOK:
Evaluate the memorability and emotional strength
of the central hook.

LYRICS:
Evaluate word choice, imagery, originality,
and lyrical quality.

RHYTHM:
Evaluate rhythm, flow, syllable balance,
and singability.

RHYME:
Evaluate rhyme quality and whether rhymes feel
natural rather than forced.

STRUCTURE:
Evaluate verse, pre-chorus, chorus, bridge,
and overall progression.

EMOTION:
Evaluate emotional impact and authenticity.

STORY:
Evaluate whether the lyrics communicate a clear
idea, narrative, or emotional journey.

ORIGINALITY:
Identify clichÃ©s, generic phrases, or predictable
songwriting choices.

ACTIONABLE SUGGESTIONS:
Give specific improvements.

SONGWRITER GROWTH:
Identify the most important songwriting skill
the author should practice next.

Be honest, specific, and constructive.

Do not rewrite the song.

Use exactly these headings.
"""

        return self._generate(
            prompt,
            Capability.STYLE_ANALYSIS,
            temperature=0.3,
            project_context=project_context
        )

    # =========================================================
    # INTERNAL GENERATION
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
You are ELIRA, a professional songwriting
assistant helping an author develop their
own creative voice.

{context_text}

IMPORTANT:

- Create original lyrics.
- Do not imitate a living songwriter's exact style.
- Avoid generic AI songwriting clichÃ©s.
- Prefer specific imagery over vague descriptions.
- Preserve the author's requested meaning.
- Do not explain creative decisions unless requested.
- Do not copy existing songs.

TASK:

{prompt}
"""

        request = AIRequest(
            user_prompt=final_prompt,
            capability=capability,
            temperature=temperature,
            max_tokens=4096
        )

        response = self.ai_manager.generate(
            request
        )

        if not response.success:

            raise RuntimeError(
                response.error
                or "Songwriting AI generation failed."
            )

        return response.content.strip()