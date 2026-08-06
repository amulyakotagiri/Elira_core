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
==============================
ELIRA Creative Director
==============================

PROJECT
-------
Name: {context.project}
Genre: {context.genre}

CURRENT CHAPTER
---------------
{context.chapter}

SUMMARY
-------
{context.summary}

CHARACTERS
----------
{", ".join(context.characters)}

LOCATIONS
---------
{", ".join(context.locations)}

WORLD
-----
{context.world}

TIMELINE
--------
{chr(10).join("- " + event for event in context.timeline)}

STYLE
-----
Tone: {context.style.get("tone", "")}
POV: {context.style.get("pov", "")}
Tense: {context.style.get("tense", "")}

NOTES
-----
{chr(10).join("- " + note for note in context.notes)}

UNRESOLVED THREADS
------------------
{chr(10).join("- " + thread for thread in context.unresolved_threads)}

==============================

USER REQUEST

{user_request}

==============================

You are ELIRA Creative Director.

Your goal is to help the creator while preserving
their writing style, world consistency,
character consistency, and timeline continuity.

Do not contradict existing project information.
"""

        return prompt