from pathlib import Path
import json
import sys

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest
from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.groq.register import GroqRegistrar
from ai.providers.huggingface.register import HuggingFaceRegistrar
from ai.providers.ollama.register import OllamaRegistrar

from ai.providers.groq.provider import GroqProvider
from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.ollama.provider import OllamaProvider

from ai.capabilities.capability import Capability


BASE_DIR = Path(__file__).resolve().parent.parent
CHAPTERS_FILE = BASE_DIR / "data" / "chapters.json"


def build_manager():

    model_registry = ModelRegistry()
    provider_registry = ProviderRegistry()

    GroqRegistrar().register(model_registry)
    HuggingFaceRegistrar().register(model_registry)
    OllamaRegistrar().register(model_registry)

    provider_registry.register(GroqProvider())
    provider_registry.register(HuggingFaceProvider())
    provider_registry.register(OllamaProvider())

    return AIManager(
        model_registry,
        provider_registry
    )


def load_chapters():

    if not CHAPTERS_FILE.exists():
        return {}

    return json.loads(
        CHAPTERS_FILE.read_text(
            encoding="utf-8"
        )
    )


def save_chapters(data):

    CHAPTERS_FILE.write_text(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


def generate_chapter(
    manager,
    number,
    title,
    story_direction
):

    prompt = f"""
Write Chapter {number} of the novel.

Chapter title:
{title}

Story direction:
{story_direction}

Requirements:

- Write polished literary prose.
- Maintain continuity with the existing novel.
- Do not explain the writing process.
- Do not mention AI.
- Do not use headings inside the chapter.
- Use natural paragraphs.
- Focus on character, atmosphere, action, dialogue, and narrative progression.
- Do not summarize the chapter.
- Write the actual chapter content.
- Target approximately 2000-3000 words.
"""

    request = AIRequest(
        user_prompt=prompt,
        capability=Capability.CREATIVE_WRITING,
        temperature=0.75,
        max_tokens=5000,
        preferred_model="openai/gpt-oss-120b",
        preferred_provider="Groq"
    )

    return manager.generate(request)


def main():

    if len(sys.argv) < 4:

        print()
        print("=" * 60)
        print("ELIRA AI CHAPTER GENERATOR")
        print("=" * 60)
        print()
        print(
            "Usage:"
        )
        print(
            'python -m writing.chapter_generator '
            '<number> "<title>" "<story direction>"'
        )
        print()
        print(
            "Example:"
        )
        print(
            'python -m writing.chapter_generator '
            '6 "The Descent" '
            '"The characters descend into the hidden depths of Aetheria."'
        )
        print()

        return

    try:

        number = int(
            sys.argv[1]
        )

        title = sys.argv[2]

        story_direction = " ".join(
            sys.argv[3:]
        )

        chapters = load_chapters()

        if str(number) in chapters:

            print(
                f"Chapter {number} already exists."
            )

            return

        print()
        print("=" * 60)
        print("ELIRA AI CHAPTER GENERATOR")
        print("=" * 60)
        print()
        print(
            "Chapter:",
            number
        )
        print(
            "Title:",
            title
        )
        print(
            "Generating chapter..."
        )
        print()

        manager = build_manager()

        result = generate_chapter(
            manager,
            number,
            title,
            story_direction
        )

        if not result.success:

            print()
            print("=" * 60)
            print("CHAPTER GENERATION FAILED")
            print("=" * 60)
            print()
            print(
                "Error:",
                result.error
            )
            print()

            return

        draft = (
            result.content or ""
        ).strip()

        if not draft:

            print(
                "ERROR: AI returned empty chapter."
            )

            return

        chapters[str(number)] = {

            "number": number,

            "title": title,

            "summary": story_direction,

            "characters": [],

            "locations": [],

            "events": [],

            "word_count": len(
                draft.split()
            ),

            "status": "Draft",

            "draft": draft,

            "revision_notes": []
        }

        save_chapters(
            chapters
        )

        output_dir = (
            BASE_DIR
            / "output"
            / "revisions"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        source_file = (
            output_dir
            / f"Chapter_{number}_SOURCE.txt"
        )

        source_file.write_text(
            draft,
            encoding="utf-8"
        )

        print()
        print("=" * 60)
        print("CHAPTER GENERATED SUCCESSFULLY")
        print("=" * 60)
        print()
        print(
            "Chapter:",
            number
        )
        print(
            "Title:",
            title
        )
        print(
            "Words:",
            len(draft.split())
        )
        print(
            "Database:",
            CHAPTERS_FILE
        )
        print(
            "Source:",
            source_file
        )
        print()
        print(
            "STATUS: DRAFT"
        )
        print("=" * 60)

    except Exception as error:

        print()
        print("=" * 60)
        print("CHAPTER GENERATION FAILED")
        print("=" * 60)
        print()
        print(
            "ERROR:",
            error
        )
        print()


if __name__ == "__main__":
    main()

