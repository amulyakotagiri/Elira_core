from dataclasses import dataclass, field
from typing import List
import re

from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


@dataclass
class WritingCritique:
    overall_score: float = 0.0

    strengths: List[str] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)

    pacing: str = ""
    character: str = ""
    dialogue: str = ""
    prose: str = ""
    world_building: str = ""
    consistency: str = ""
    author_growth: str = ""


class WritingCritic:
    """
    ELIRA AI Writing Critic.

    Supports:
    - passage critique
    - chapter critique
    - pacing analysis
    - character analysis
    - dialogue analysis
    - prose analysis
    - world-building analysis
    - consistency analysis
    - actionable suggestions
    - author growth
    """

    def __init__(
        self,
        ai_manager,
        project_context=None
    ):
        self.ai_manager = ai_manager
        self.project_context = project_context

    # =========================================================
    # NORMAL TEXT CRITIQUE
    # =========================================================

    def critique(
        self,
        text: str,
        project_context=None
    ) -> WritingCritique:

        if not text or not text.strip():

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "No text was provided for critique."
                ],
                suggestions=[
                    "Provide text to analyze."
                ]
            )

        context = (
            project_context
            or self.project_context
        )

        prompt = self._build_prompt(
            text,
            context
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.DEVELOPMENTAL_EDITING,
            temperature=0.3,
            max_tokens=4096
        )

        response = self.ai_manager.generate(
            request
        )

        if not response.success:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "AI critic failed."
                ],
                suggestions=[
                    response.error
                    or "Unknown AI error."
                ]
            )

        return self._parse_response(
            response.content
        )

    # =========================================================
    # COMPLETE CHAPTER CRITIQUE
    # =========================================================

    def critique_chapter(
        self,
        chapter,
        project_context=None
    ) -> WritingCritique:

        if chapter is None:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "Chapter was not provided."
                ],
                suggestions=[
                    "Provide a valid chapter."
                ]
            )

        # -----------------------------------------------------
        # IMPORTANT:
        # Your ChapterManager stores chapter text in "draft".
        # -----------------------------------------------------

        content = self._get_chapter_content(
            chapter
        )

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

        if not content:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    f"Chapter {chapter_number} contains no content."
                ],
                suggestions=[
                    "The chapter object was found, but its "
                    "draft/content field is empty."
                ]
            )

        context = (
            project_context
            or self.project_context
        )

        prompt = self._build_chapter_prompt(
            chapter_number,
            chapter_title,
            content,
            context
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.DEVELOPMENTAL_EDITING,
            temperature=0.3,
            max_tokens=4096
        )

        response = self.ai_manager.generate(
            request
        )

        if not response.success:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "AI chapter critic failed."
                ],
                suggestions=[
                    response.error
                    or "Unknown AI error."
                ]
            )

        return self._parse_response(
            response.content
        )

    # =========================================================
    # GET CHAPTER CONTENT
    # =========================================================

    def _get_chapter_content(
        self,
        chapter
    ) -> str:
        """
        Get the actual saved manuscript text from a Chapter object.

        ChapterManager stores the manuscript in chapter.draft.
        """

        if chapter is None:
            return ""

        # Primary source: ChapterManager stores the manuscript here.
        draft = getattr(
            chapter,
            "draft",
            None
        )

        if isinstance(draft, str):
            draft = draft.strip()

            if draft:
                return draft

        # Fallback fields for compatibility.
        for field_name in (
            "content",
            "text",
            "body",
            "existing_content"
        ):
            value = getattr(
                chapter,
                field_name,
                None
            )

            if isinstance(value, str):
                value = value.strip()

                if value:
                    return value

        return ""
    # =========================================================
    # BUILD NORMAL CRITIQUE PROMPT
    # =========================================================

    def _build_prompt(
        self,
        text,
        context
    ):

        project_information = (
            self._context_text(context)
        )

        return f"""
You are ELIRA AI Writing Critic.

Your purpose is to help the author become a better writer.

Do NOT rewrite the supplied text.

Do NOT merely praise the author.

Be honest, specific, constructive, and practical.

{project_information}

============================================================
TEXT TO CRITIQUE
============================================================

{text}

============================================================
ANALYZE
============================================================

Analyze:

- overall writing quality
- strengths
- weaknesses
- pacing
- character development
- dialogue
- prose
- sentence structure
- sentence rhythm
- world-building
- POV
- tense
- continuity
- repetition
- clichÃ©s
- filter words
- show versus tell
- emotional depth
- sensory detail
- scene tension
- author growth

============================================================
REQUIRED OUTPUT
============================================================

OVERALL SCORE:
Give a score from 0 to 10.

STRENGTHS:
Give 3 to 5 specific strengths.

WEAKNESSES:
Give 3 to 5 specific weaknesses.

PACING:
Give a detailed analysis.

CHARACTER:
Give a detailed analysis.

DIALOGUE:
Analyze spoken dialogue.
If there is no dialogue, explicitly say so.

PROSE:
Give a detailed analysis.

WORLD-BUILDING:
Give a detailed analysis.

CONSISTENCY:
Analyze POV, tense, continuity,
character behavior and world rules.

ACTIONABLE SUGGESTIONS:
Give 3 to 7 concrete improvements.

AUTHOR GROWTH:
Explain the 2 or 3 most important writing skills
the author should practice next.

============================================================
RULES
============================================================

Use these exact headings:

OVERALL SCORE:
STRENGTHS:
WEAKNESSES:
PACING:
CHARACTER:
DIALOGUE:
PROSE:
WORLD-BUILDING:
CONSISTENCY:
ACTIONABLE SUGGESTIONS:
AUTHOR GROWTH:

For STRENGTHS, WEAKNESSES and
ACTIONABLE SUGGESTIONS use "- " bullets.

Do not add other headings.

Do not rewrite the story.

Do not invent information.

Return only the critique.
"""

    # =========================================================
    # BUILD CHAPTER CRITIQUE PROMPT
    # =========================================================

    def _build_chapter_prompt(
        self,
        chapter_number,
        chapter_title,
        content,
        context
    ):

        project_information = (
            self._context_text(context)
        )

        return f"""
You are ELIRA AI Manuscript Chapter Critic.

Analyze the COMPLETE manuscript chapter below.

This is a full chapter, not a small excerpt.

The author wants professional-level feedback
to improve a rough manuscript toward publishable-quality fiction.

Do NOT rewrite the chapter.

Do NOT continue the story.

Do NOT summarize the chapter.

Critique the author's actual writing.

{project_information}

============================================================
CHAPTER INFORMATION
============================================================

Chapter Number:
{chapter_number}

Chapter Title:
{chapter_title}

Word Count:
{len(content.split())}

============================================================
CHAPTER
============================================================

{content}

============================================================
ANALYZE
============================================================

Look specifically for:

- duplicate paragraphs
- repeated sentences
- repeated ideas
- repeated emotional beats
- run-on sentences
- sentence fragments
- weak sentence rhythm
- filter words
- clichÃ©s
- generic descriptions
- excessive adjectives
- show versus tell
- character agency
- character motivation
- emotional depth
- dialogue
- action clarity
- scene pacing
- tension
- POV consistency
- tense consistency
- timeline consistency
- world-building
- sensory detail
- prose quality
- unnecessary exposition
- paragraph structure
- continuity problems

============================================================
REQUIRED OUTPUT
============================================================

OVERALL SCORE:
Give a score from 0 to 10.

STRENGTHS:
Give 3 to 5 specific strengths.

WEAKNESSES:
Give 3 to 5 specific weaknesses.

PACING:
Analyze the chapter's pacing in detail.

CHARACTER:
Analyze important characters' agency,
motivation, emotional depth and development.

DIALOGUE:
Analyze spoken dialogue.
If there is no spoken dialogue, explicitly state that.

PROSE:
Analyze sentence structure, rhythm,
word choice, imagery, clichÃ©s, filter words,
show-vs-tell and sensory detail.

WORLD-BUILDING:
Analyze setting, atmosphere, lore,
specificity and originality.

CONSISTENCY:
Analyze POV, tense, character behavior,
timeline and continuity.

ACTIONABLE SUGGESTIONS:
Give 3 to 7 specific editing actions.

AUTHOR GROWTH:
Identify the 2 or 3 most important writing skills
the author should focus on next.

============================================================
IMPORTANT
============================================================

For every important problem explain:

WHAT is wrong.

WHY it weakens the writing.

HOW the author can improve it.

Do not simply say "improve your prose".

Give practical advice.

============================================================
OUTPUT RULES
============================================================

Use EXACTLY these headings:

OVERALL SCORE:
STRENGTHS:
WEAKNESSES:
PACING:
CHARACTER:
DIALOGUE:
PROSE:
WORLD-BUILDING:
CONSISTENCY:
ACTIONABLE SUGGESTIONS:
AUTHOR GROWTH:

For STRENGTHS, WEAKNESSES and
ACTIONABLE SUGGESTIONS use "- " bullets.

Do not add any other headings.

Do not rewrite the chapter.

Do not invent facts.

Return ONLY the critique.
"""

    # =========================================================
    # PROJECT CONTEXT
    # =========================================================

    def _context_text(
        self,
        context
    ):

        if context is None:
            return ""

        try:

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

            chapter = getattr(
                context,
                "chapter",
                ""
            )

            characters = getattr(
                context,
                "characters",
                []
            )

            locations = getattr(
                context,
                "locations",
                []
            )

            world = getattr(
                context,
                "world",
                ""
            )

            style = getattr(
                context,
                "style",
                {}
            )

            timeline = getattr(
                context,
                "timeline",
                []
            )

            return f"""
============================================================
PROJECT CONTEXT
============================================================

Project:
{project}

Genre:
{genre}

Current Chapter:
{chapter}

Characters:
{", ".join(
    str(character)
    for character in characters
)}

Locations:
{", ".join(
    str(location)
    for location in locations
)}

World:
{world}

Style:
{style}

Timeline:
{chr(10).join(
    "- " + str(event)
    for event in timeline
)}
"""

        except Exception:

            return ""

    # =========================================================
    # PARSE RESPONSE
    # =========================================================
    def _parse_response(
        self,
        content: str
    ) -> WritingCritique:

        score = 0.0
        strengths = []
        weaknesses = []
        suggestions = []

        pacing = ""
        character = ""
        dialogue = ""
        prose = ""
        world_building = ""
        consistency = ""
        author_growth = ""

        current_section = ""

        if not content or not content.strip():

            return WritingCritique(
            overall_score=score,
            strengths=strengths,
            weaknesses=weaknesses,
            suggestions=suggestions,
            pacing=pacing.strip(),
            character=character.strip(),
            dialogue=dialogue.strip(),
            prose=prose.strip(),
            world_building=world_building.strip(),
            consistency=consistency.strip(),
            author_growth=author_growth.strip()
        )

        lines = content.splitlines()

        for line in lines:

            stripped = line.strip()

            if not stripped:
                continue

            # Remove Markdown formatting.
            cleaned = stripped.replace(
                "**",
                ""
            ).replace(
                "__",
                ""
            ).replace(
                "`",
                ""
            ).strip()

            upper = cleaned.upper()

            # =================================================
            # OVERALL SCORE
            # =================================================

            if upper.startswith(
                "OVERALL SCORE"
            ):

                match = re.search(
                    r"OVERALL\s*SCORE\s*:\s*"
                    r"([0-9]+(?:\.[0-9]+)?)"
                    r"\s*(?:/|OUT OF)\s*10",
                    upper
                )

                if match:

                    try:
                        score = float(
                            match.group(1)
                        )

                    except Exception:
                        score = 0.0

                else:

                    # Fallback if AI omitted "/10"
                    match = re.search(
                        r"OVERALL\s*SCORE\s*:\s*"
                        r"([0-9]+(?:\.[0-9]+)?)",
                        upper
                    )

                    if match:

                        try:
                            score = float(
                                match.group(1)
                            )

                        except Exception:
                            score = 0.0

                current_section = "score"
                continue

            # =================================================
            # SECTION DETECTION
            # =================================================

            if upper in (
                "STRENGTHS:",
                "STRENGTHS"
            ):

                current_section = "strengths"
                continue

            if upper in (
                "WEAKNESSES:",
                "WEAKNESSES"
            ):

                current_section = "weaknesses"
                continue

            if upper in (
                "PACING:",
                "PACING"
            ):

                current_section = "pacing"
                continue

            if upper in (
                "CHARACTER:",
                "CHARACTER"
            ):

                current_section = "character"
                continue

            if upper in (
                "DIALOGUE:",
                "DIALOGUE"
            ):

                current_section = "dialogue"
                continue

            if upper in (
                "PROSE:",
                "PROSE"
            ):

                current_section = "prose"
                continue

            if upper in (
                "WORLD-BUILDING:",
                "WORLD-BUILDING",
                "WORLD BUILDING:",
                "WORLD BUILDING"
            ):

                current_section = "world"
                continue

            if upper in (
                "CONSISTENCY:",
                "CONSISTENCY"
            ):

                current_section = "consistency"
                continue

            if upper in (
                "ACTIONABLE SUGGESTIONS:",
                "ACTIONABLE SUGGESTIONS"
            ):

                current_section = "suggestions"
                continue

            if upper in (
                "AUTHOR GROWTH:",
                "AUTHOR GROWTH"
            ):

                current_section = "growth"
                continue

            # =================================================
            # CONTENT
            # =================================================

            if current_section == "strengths":

                strengths.append(
                    self._clean_item(
                        cleaned
                    )
                )

            elif current_section == "weaknesses":

                weaknesses.append(
                    self._clean_item(
                        cleaned
                    )
                )

            elif current_section == "suggestions":

                suggestions.append(
                    self._clean_item(
                        cleaned
                    )
                )

            elif current_section == "pacing":

                pacing += cleaned + " "

            elif current_section == "character":

                character += cleaned + " "

            elif current_section == "dialogue":

                dialogue += cleaned + " "

            elif current_section == "prose":

                prose += cleaned + " "

            elif current_section == "world":

                world_building += cleaned + " "

            elif current_section == "consistency":

                consistency += cleaned + " "

            elif current_section == "growth":

                author_growth += cleaned + " "

        # =====================================================
        # CLEAN EMPTY LIST ITEMS
        # =====================================================

        strengths = [
            item
            for item in strengths
            if item
        ]

        weaknesses = [
            item
            for item in weaknesses
            if item
        ]

        suggestions = [
            item
            for item in suggestions
            if item
        ]

        # =====================================================
        # FALLBACK SCORE
        # =====================================================

        if score < 0:
            score = 0.0

        if score > 10:
            score = 10.0

        return WritingCritique(
            overall_score=score,
            strengths=strengths,
            weaknesses=weaknesses,
            suggestions=suggestions,
            pacing=pacing.strip(),
            character=character.strip(),
            dialogue=dialogue.strip(),
            prose=prose.strip(),
            world_building=world_building.strip(),
            consistency=consistency.strip(),
            author_growth=author_growth.strip()
        )

    # =========================================================
    # CLEAN BULLET
    # =========================================================

    def _clean_item(
        self,
        text: str
    ) -> str:

        text = text.strip()

        text = re.sub(
            r"^[-*â€¢]\s*",
            "",
            text
        )

        text = re.sub(
            r"^\d+[\.\)]\s*",
            "",
            text
        )

        text = (
            text
            .replace("**", "")
            .replace("__", "")
            .strip()
        )

        return text