from dataclasses import dataclass, field
from typing import List

from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability


@dataclass
class ChapterCritique:
    chapter_number: int
    chapter_title: str
    word_count: int

    overall_score: float = 0.0

    strengths: List[str] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)

    pacing: str = ""
    character: str = ""
    dialogue: str = ""
    prose: str = ""
    world_building: str = ""
    consistency: str = ""

    suggestions: List[str] = field(default_factory=list)
    author_growth: str = ""

    error: str = ""


class ChapterCritic:
    """
    AI-powered manuscript chapter critic.

    Reads the actual chapter draft from:
        chapter.draft
    """

    def __init__(
        self,
        ai_manager,
        chapter_manager
    ):
        self.ai_manager = ai_manager
        self.chapter_manager = chapter_manager

    # ==========================================================
    # PUBLIC API
    # ==========================================================

    def critique_chapter(
        self,
        chapter_number: int
    ) -> ChapterCritique:

        chapter = self.chapter_manager.get_chapter(
            chapter_number
        )

        if chapter is None:

            return ChapterCritique(
                chapter_number=chapter_number,
                chapter_title=f"Chapter {chapter_number}",
                word_count=0,
                overall_score=0,
                weaknesses=[
                    f"Chapter {chapter_number} was not found."
                ],
                suggestions=[
                    "Choose a chapter that exists in the manuscript."
                ],
                error=f"Chapter {chapter_number} was not found."
            )

        # ------------------------------------------------------
        # IMPORTANT:
        # ChapterManager stores the actual manuscript text
        # in chapter.draft.
        # ------------------------------------------------------

        content = getattr(
            chapter,
            "draft",
            ""
        )

        if content is None:
            content = ""

        content = str(content).strip()

        word_count = len(
            content.split()
        )

        # ------------------------------------------------------
        # EMPTY CHAPTER
        # ------------------------------------------------------

        if not content:

            return ChapterCritique(
                chapter_number=chapter_number,
                chapter_title=chapter.title,
                word_count=word_count,
                overall_score=0,
                weaknesses=[
                    "Chapter contains no content."
                ],
                suggestions=[
                    "The chapter object was found, "
                    "but its draft field is empty."
                ],
                author_growth=(
                    "Add actual manuscript content before "
                    "running the AI chapter critic."
                ),
                error="Chapter draft is empty."
            )

        # ------------------------------------------------------
        # BUILD AI PROMPT
        # ------------------------------------------------------

        prompt = f"""
You are ELIRA AI Manuscript Critic.

Critically evaluate the following complete manuscript chapter.

Your job is NOT to rewrite the chapter.

Your job is to help the author improve.

Analyze:

- overall quality
- strengths
- weaknesses
- pacing
- character development
- dialogue
- prose
- world-building
- consistency
- actionable improvements
- author growth

Be honest and specific.

Do not give an artificially high score.

Base every criticism on the actual chapter.

Pay particular attention to:

1. Repetition
2. Run-on sentences
3. Filter words
4. ClichÃ©s
5. Weak verbs
6. Telling instead of showing
7. Character agency
8. Dialogue
9. Emotional depth
10. Scene pacing
11. POV consistency
12. Tense consistency
13. World-building originality
14. Continuity problems
15. Grammar and readability

Return the result using EXACTLY these headings:

OVERALL SCORE: X/10

STRENGTHS:
- item
- item
- item

WEAKNESSES:
- item
- item
- item

PACING:
Detailed paragraph.

CHARACTER:
Detailed paragraph.

DIALOGUE:
Detailed paragraph.

PROSE:
Detailed paragraph.

WORLD-BUILDING:
Detailed paragraph.

CONSISTENCY:
Detailed paragraph.

ACTIONABLE SUGGESTIONS:
- item
- item
- item

AUTHOR GROWTH:
Detailed paragraph.

Do not add any other headings.

============================================================
CHAPTER INFORMATION
============================================================

Chapter Number:
{chapter.number}

Chapter Title:
{chapter.title}

Word Count:
{word_count}

============================================================
CHAPTER CONTENT
============================================================

{content}

============================================================

Remember:

Do not rewrite the chapter.

Do not summarize the chapter.

Critique the actual writing.

Give practical advice that will help the author become a better writer.
"""

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.DEVELOPMENTAL_EDITING,
            temperature=0.2,
            max_tokens=4096
        )

        # ------------------------------------------------------
        # CALL AI
        # ------------------------------------------------------

        response = self.ai_manager.generate(
            request
        )

        if not response.success:

            return ChapterCritique(
                chapter_number=chapter.number,
                chapter_title=chapter.title,
                word_count=word_count,
                overall_score=0,
                weaknesses=[
                    "AI critic failed."
                ],
                suggestions=[
                    response.error or
                    "Unknown AI error."
                ],
                error=(
                    response.error or
                    "Unknown AI error."
                )
            )

        return self._parse_response(
            response.content,
            chapter.number,
            chapter.title,
            word_count
        )

    # ==========================================================
    # PARSER
    # ==========================================================

    def _parse_response(
        self,
        content: str,
        chapter_number: int,
        chapter_title: str,
        word_count: int
    ) -> ChapterCritique:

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

        lines = content.splitlines()

        for line in lines:

            stripped = line.strip()

            if not stripped:
                continue

            upper = stripped.upper()

            # --------------------------------------------------
            # SCORE
            # --------------------------------------------------

            if upper.startswith(
                "OVERALL SCORE:"
            ):

                try:

                    value = stripped.split(
                        ":",
                        1
                    )[1].strip()

                    score = float(
                        value.split(
                            "/",
                            1
                        )[0].strip()
                    )

                except Exception:

                    score = 0.0

                current_section = "score"

                continue

            # --------------------------------------------------
            # HEADINGS
            # --------------------------------------------------

            if upper == "STRENGTHS:":

                current_section = "strengths"
                continue

            if upper == "WEAKNESSES:":

                current_section = "weaknesses"
                continue

            if upper == "PACING:":

                current_section = "pacing"
                continue

            if upper == "CHARACTER:":

                current_section = "character"
                continue

            if upper == "DIALOGUE:":

                current_section = "dialogue"
                continue

            if upper == "PROSE:":

                current_section = "prose"
                continue

            if upper == "WORLD-BUILDING:":

                current_section = "world"
                continue

            if upper == "CONSISTENCY:":

                current_section = "consistency"
                continue

            if upper == "ACTIONABLE SUGGESTIONS:":

                current_section = "suggestions"
                continue

            if upper == "AUTHOR GROWTH:":

                current_section = "growth"
                continue

            # --------------------------------------------------
            # CONTENT
            # --------------------------------------------------

            if current_section == "strengths":

                strengths.append(
                    self._clean_item(
                        stripped
                    )
                )

            elif current_section == "weaknesses":

                weaknesses.append(
                    self._clean_item(
                        stripped
                    )
                )

            elif current_section == "suggestions":

                suggestions.append(
                    self._clean_item(
                        stripped
                    )
                )

            elif current_section == "pacing":

                pacing += stripped + " "

            elif current_section == "character":

                character += stripped + " "

            elif current_section == "dialogue":

                dialogue += stripped + " "

            elif current_section == "prose":

                prose += stripped + " "

            elif current_section == "world":

                world_building += stripped + " "

            elif current_section == "consistency":

                consistency += stripped + " "

            elif current_section == "growth":

                author_growth += stripped + " "

        # ------------------------------------------------------
        # CLEAN EMPTY SECTIONS
        # ------------------------------------------------------

        pacing = pacing.strip()
        character = character.strip()
        dialogue = dialogue.strip()
        prose = prose.strip()
        world_building = world_building.strip()
        consistency = consistency.strip()
        author_growth = author_growth.strip()

        return ChapterCritique(
            chapter_number=chapter_number,
            chapter_title=chapter_title,
            word_count=word_count,
            overall_score=score,
            strengths=strengths,
            weaknesses=weaknesses,
            pacing=pacing,
            character=character,
            dialogue=dialogue,
            prose=prose,
            world_building=world_building,
            consistency=consistency,
            suggestions=suggestions,
            author_growth=author_growth
        )

    # ==========================================================
    # CLEAN BULLET
    # ==========================================================

    @staticmethod
    def _clean_item(
        text: str
    ) -> str:

        text = text.strip()

        if text.startswith("-"):

            text = text[1:].strip()

        if text.startswith("*"):

            text = text[1:].strip()

        return text