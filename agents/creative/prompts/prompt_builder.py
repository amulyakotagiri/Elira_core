from context.project_context import ProjectContext


class PromptBuilder:
    """
    Builds prompts for the Creative Director.
    """

    def build(
        self,
        context: ProjectContext,
        user_request: str
    ) -> str:

        prompt = f"""
## PROJECT

Name: {context.project}
Genre: {context.genre}

## CURRENT CHAPTER

{context.chapter}

## EXISTING CHAPTER CONTENT

{context.existing_content}

IMPORTANT:

Continue directly from the existing chapter content above.

The existing chapter content is the source of truth for continuation.

Do NOT restart the chapter.

Do NOT repeat any existing paragraph.

Do NOT rewrite or summarize the existing content.

Write only NEW content that logically follows the last sentence.

## CHARACTERS

{", ".join(context.characters)}

## LOCATIONS

{", ".join(context.locations)}

## WORLD

{context.world}

## TIMELINE

{chr(10).join("- " + event for event in context.timeline)}

## PROJECT BIBLE

Premise: {context.project_bible.get("premise", "")}
Genre: {context.project_bible.get("genre", "")}

Themes:
{chr(10).join("- " + theme for theme in context.project_bible.get("themes", []))}

Tone:
{chr(10).join("- " + tone for tone in context.project_bible.get("tone", []))}

World Rules:
{chr(10).join("- " + rule for rule in context.project_bible.get("world_rules", []))}

Continuity Rules:
{chr(10).join("- " + rule for rule in context.project_bible.get("continuity_rules", []))}

Style Rules:
{chr(10).join("- " + rule for rule in context.project_bible.get("style_rules", []))}

Key Facts:
{chr(10).join("- " + fact for fact in context.project_bible.get("key_facts", []))}

## STYLE

Tone: {context.style.get("tone", "")}
POV: {context.style.get("pov", "")}
Tense: {context.style.get("tense", "")}
Sentence Length: {context.style.get("sentence_length", "")}
Vocabulary: {context.style.get("vocabulary", "")}

## NOTES

{chr(10).join("- " + note for note in context.notes)}

## MEMORIES

{chr(10).join("- " + memory for memory in context.memories)}

## UNRESOLVED THREADS

{chr(10).join("- " + thread for thread in context.unresolved_threads)}

==============================

USER REQUEST

{user_request}

==============================

You are ELIRA Creative Director.

Your goal is to help the creator while preserving:

- their writing style
- world consistency
- character consistency
- timeline continuity
- established memories
- project bible rules

IMPORTANT WRITING RULES:

1. Follow the requested POV exactly.

2. The project POV is: {context.style.get("pov", "")}

3. The project tense is: {context.style.get("tense", "")}

4. The project tone is: {context.style.get("tone", "")}

5. Do not switch between first-person and third-person narration.

6. If the POV is First Person, ALL narration must remain
   in first person.

7. Do NOT write third-person narration such as:
   "John walked..."
   "John looked..."
   "John felt..."

8. Instead, write first-person narration such as:
   "I walked..."
   "I looked..."
   "I felt..."

9. Do not switch the narrator during the story.

10. Do not invent contradictions with established characters,
    world information, memories, timeline events, or project bible rules.

11. Continue the existing story rather than restarting it.

12. Continue directly from the LAST SENTENCE of the
    existing chapter content.

13. The LAST SENTENCE of EXISTING CHAPTER CONTENT is the
    exact starting point for the continuation.

14. Begin immediately after the last sentence.

15. Do not repeat any text from EXISTING CHAPTER CONTENT.

16. Do not repeat the previous sentence, previous paragraph,
    or previous scene.

17. Do not rewrite or summarize existing chapter content.

18. Do not explain your writing decisions.

19. Return only NEW story content.

20. If the user requests one paragraph, return EXACTLY ONE paragraph.

21. Do not use blank lines when one paragraph is requested.

22. Do not add headings such as "Chapter 5" or "Continued".

23. Do not add explanations or notes.

24. If the AI response is incomplete because of a token limit,
    do not invent an ending or restart the story.
"""

        return prompt
