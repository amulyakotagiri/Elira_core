from dataclasses import dataclass, field
import re

from ai.manager.ai_manager import AIManager
from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest
@dataclass
class WritingCritique:

    overall_score: float = 0

    strengths: list[str] = field(
        default_factory=list
    )

    weaknesses: list[str] = field(
        default_factory=list
    )

    pacing: str = ""

    character: str = ""

    dialogue: str = ""

    prose: str = ""

    world_building: str = ""

    consistency: str = ""

    suggestions: list[str] = field(
        default_factory=list
    )

    author_growth: str = ""


class WritingCritic:

    """
    ELIRA Manuscript Writing Critic.

    Critiques complete chapters using the AI
    developmental editing capability.
    """

    def __init__(
        self,
        ai_manager=None,
        project_context=None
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
    # GET CHAPTER CONTENT
    # =========================================================

    def _get_chapter_content(
        self,
        chapter
    ):

        if chapter is None:
            return ""

        # ChapterManager stores manuscript text
        # primarily inside "draft".

        draft = getattr(
            chapter,
            "draft",
            None
        )

        if draft:
            return str(draft)

        content = getattr(
            chapter,
            "content",
            None
        )

        if content:
            return str(content)

        text = getattr(
            chapter,
            "text",
            None
        )

        if text:
            return str(text)

        return ""

    # =========================================================
    # BUILD CHAPTER PROMPT
    # =========================================================

    def _build_chapter_prompt(
        self,
        chapter_number,
        chapter_title,
        content,
        project_context
    ):

        return f"""
You are ELIRA, a professional developmental editor.

Critique the following manuscript chapter.

CHAPTER NUMBER:
{chapter_number}

CHAPTER TITLE:
{chapter_title}

PROJECT CONTEXT:
{project_context}

MANUSCRIPT:
{content}

Provide a detailed developmental critique.

You MUST use exactly these section headings:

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

For OVERALL SCORE, provide a score from 0 to 10.

For STRENGTHS, provide multiple bullet points.

For WEAKNESSES, provide multiple bullet points.

For ACTIONABLE SUGGESTIONS, provide multiple bullet points.

For all other sections, provide detailed paragraphs.

Focus on:
- Story quality
- Pacing
- Character development
- Dialogue
- Prose
- World-building
- Continuity
- Repetition
- Narrative clarity
- Reader engagement
- Author improvement

Do not omit any section.
""".strip()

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
        # Get manuscript content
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
                    "The chapter object was found, "
                    "but its draft/content field is empty."
                ]
            )

        # -----------------------------------------------------
        # Project context
        # -----------------------------------------------------

        context = (
            project_context
            or self.project_context
        )

        # -----------------------------------------------------
        # Build prompt
        # -----------------------------------------------------

        prompt = self._build_chapter_prompt(
            chapter_number,
            chapter_title,
            content,
            context
        )

        # -----------------------------------------------------
        # AI request
        # -----------------------------------------------------

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.DEVELOPMENTAL_EDITING,
            temperature=0.3,
            max_tokens=4096
        )

        # -----------------------------------------------------
        # Generate critique
        # -----------------------------------------------------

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

        if not response.content:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "AI chapter critic returned an empty response."
                ],
                suggestions=[
                    "Retry the chapter critique."
                ]
            )

        # -----------------------------------------------------
        # Parse response
        # -----------------------------------------------------

        critique = self._parse_response(
            response.content
        )

        if critique is None:

            return WritingCritique(
                overall_score=0,
                weaknesses=[
                    "AI critique parser returned no result."
                ],
                suggestions=[
                    "The AI response could not be parsed."
                ]
            )

        return critique

    # =========================================================
    # PARSE AI RESPONSE
    # =========================================================

    def _parse_response(
        self,
        response
    ):
        """
        Parse an AI-generated writing critique.

        Supports:
        - Markdown headings
        - Bold headings
        - Headings with colons
        - Inline heading content
        - Numbered lists
        - Bullet lists
        - OVERALL SCORE formats
        - Multi-line section content
        """

        if not response:
            return WritingCritique(
                overall_score=0
            )

        text = str(response).strip()

        critique = WritingCritique()

        sections = {
            "STRENGTHS": "strengths",
            "WEAKNESSES": "weaknesses",
            "PACING": "pacing",
            "CHARACTER": "character",
            "DIALOGUE": "dialogue",
            "PROSE": "prose",
            "WORLD-BUILDING": "world_building",
            "WORLD BUILDING": "world_building",
            "CONSISTENCY": "consistency",
            "ACTIONABLE SUGGESTIONS": "suggestions",
            "AUTHOR GROWTH": "author_growth"
        }

        current = None

        lines = text.splitlines()

        for raw_line in lines:

            stripped = raw_line.strip()

            if not stripped:
                continue

            # -------------------------------------------------
            # CLEAN MARKDOWN
            # -------------------------------------------------

            line = stripped

            line = re.sub(
                r"^#{1,6}\s*",
                "",
                line
            )

            line = line.replace("**", "")
            line = line.replace("__", "")

            line = line.strip()

            if not line:
                continue

            # -------------------------------------------------
            # OVERALL SCORE
            # -------------------------------------------------

            score_match = re.search(
                r"(?:OVERALL\s*SCORE|SCORE)\s*[:\-]?\s*"
                r"(\d+(?:\.\d+)?)"
                r"(?:\s*/\s*10|\s+OUT\s+OF\s+10)?",
                line,
                re.IGNORECASE
            )

            if score_match:

                try:

                    score = float(
                        score_match.group(1)
                    )

                    critique.overall_score = max(
                        0.0,
                        min(
                            10.0,
                            score
                        )
                    )

                except (
                    ValueError,
                    TypeError
                ):
                    pass

                continue

            # -------------------------------------------------
            # NORMALIZE HEADING
            # -------------------------------------------------

            normalized = re.sub(
                r"[:\-]+\s*$",
                "",
                line
            ).strip()

            upper = normalized.upper()

            # -------------------------------------------------
            # EXACT SECTION HEADING
            # -------------------------------------------------

            if upper in sections:

                current = sections[upper]

                continue

            # -------------------------------------------------
            # INLINE SECTION HEADING
            #
            # Example:
            # PACING: The pacing is strong.
            # CHARACTER: Alice needs more agency.
            # -------------------------------------------------

            inline_match = re.match(
                r"^(STRENGTHS|WEAKNESSES|PACING|CHARACTER|"
                r"DIALOGUE|PROSE|WORLD[- ]BUILDING|CONSISTENCY|"
                r"ACTIONABLE SUGGESTIONS|AUTHOR GROWTH)"
                r"\s*:\s*(.*)$",
                line,
                re.IGNORECASE
            )

            if inline_match:

                heading = (
                    inline_match.group(1)
                    .upper()
                    .replace("-", " ")
                )

                heading = re.sub(
                    r"\s+",
                    " ",
                    heading
                ).strip()

                if heading == "WORLD BUILDING":
                    heading = "WORLD BUILDING"

                current = sections.get(
                    heading
                )

                inline_content = (
                    inline_match.group(2).strip()
                )

                if (
                    inline_content
                    and current is not None
                ):

                    if current in (
                        "strengths",
                        "weaknesses",
                        "suggestions"
                    ):

                        inline_content = re.sub(
                            r"^[-*]\s*",
                            "",
                            inline_content
                        )

                        inline_content = re.sub(
                            r"^\d+[.)]\s*",
                            "",
                            inline_content
                        )

                        if inline_content:
                            getattr(
                                critique,
                                current
                            ).append(
                                inline_content
                            )

                    else:

                        setattr(
                            critique,
                            current,
                            inline_content
                        )

                continue

            # -------------------------------------------------
            # SEPARATOR
            # -------------------------------------------------

            if re.fullmatch(
                r"[-_=]{2,}",
                line
            ):
                continue

            # -------------------------------------------------
            # IGNORE STRAY MARKDOWN
            # -------------------------------------------------

            if line in (
                "*",
                "-",
                "--",
                "---"
            ):
                continue

            # -------------------------------------------------
            # NO ACTIVE SECTION
            # -------------------------------------------------

            if current is None:
                continue

            # -------------------------------------------------
            # LIST SECTIONS
            # -------------------------------------------------

            if current in (
                "strengths",
                "weaknesses",
                "suggestions"
            ):

                item = line

                item = re.sub(
                    r"^[-*]\s*",
                    "",
                    item
                )

                item = re.sub(
                    r"^\d+[.)]\s*",
                    "",
                    item
                )

                item = item.strip()

                if not item:
                    continue

                # Ignore separator artifacts
                if item in (
                    "-",
                    "--",
                    "---"
                ):
                    continue

                getattr(
                    critique,
                    current
                ).append(
                    item
                )

            # -------------------------------------------------
            # TEXT SECTIONS
            # -------------------------------------------------

            else:

                existing = getattr(
                    critique,
                    current
                )

                if existing:

                    setattr(
                        critique,
                        current,
                        existing + " " + line
                    )

                else:

                    setattr(
                        critique,
                        current,
                        line
                    )

        return critique
