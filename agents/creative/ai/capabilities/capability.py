from enum import Enum


class Capability(str, Enum):
    """
    AI capabilities supported by ELIRA Creative Director.
    """

    # ===== Creative =====

    CREATIVE_WRITING = "creative_writing"

    BRAINSTORMING = "brainstorming"

    STORY_CONTINUATION = "story_continuation"

    STORY_PLANNING = "story_planning"

    DIALOGUE_GENERATION = "dialogue_generation"

    SCENE_GENERATION = "scene_generation"

    CHARACTER_CREATION = "character_creation"

    CHARACTER_ANALYSIS = "character_analysis"

    WORLD_BUILDING = "world_building"

    TIMELINE_ANALYSIS = "timeline_analysis"

    STORY_CONTINUITY = "story_continuity"

    CHAPTER_SUMMARIZATION = "chapter_summarization"

    # ===== Editing =====

    STRUCTURAL_EDITING = "structural_editing"

    DEVELOPMENTAL_EDITING = "developmental_editing"

    LINE_EDITING = "line_editing"

    PROOFREADING = "proofreading"

    STYLE_ANALYSIS = "style_analysis"

    STYLE_TRANSFER = "style_transfer"

    # ===== Knowledge =====

    RESEARCH = "research"

    FACT_CHECKING = "fact_checking"

    SUMMARIZATION = "summarization"

    DOCUMENTATION = "documentation"

    KNOWLEDGE_EXTRACTION = "knowledge_extraction"

    # ===== Reasoning =====

    LONG_CONTEXT_REASONING = "long_context_reasoning"

    PLANNING = "planning"

    TASK_DECOMPOSITION = "task_decomposition"

    DECISION_SUPPORT = "decision_support"

    # ===== Marketing =====

    SOCIAL_MEDIA = "social_media"

    CONTENT_REPURPOSING = "content_repurposing"

    SEO_WRITING = "seo_writing"

    COPYWRITING = "copywriting"

    BRAND_STRATEGY = "brand_strategy"

    # ===== Publishing =====

    BOOK_FORMATTING = "book_formatting"

    METADATA_GENERATION = "metadata_generation"

    PUBLISHING_ASSISTANCE = "publishing_assistance"