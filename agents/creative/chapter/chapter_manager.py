import json
import os

from schemas.chapter import Chapter


class ChapterManager:
    """
    Manages chapters in a creative project.

    Chapters are persisted to disk so that generated
    content survives program restarts.
    """

    def __init__(self, storage_file="data/chapters.json"):

        self.chapters = {}

        self.storage_file = storage_file

        self._load()

    # ==================================================
    # STORAGE
    # ==================================================

    def _ensure_storage_directory(self):

        directory = os.path.dirname(
            self.storage_file
        )

        if directory:
            os.makedirs(
                directory,
                exist_ok=True
            )

    def _save(self):

        self._ensure_storage_directory()

        data = {}

        for number, chapter in self.chapters.items():

            data[str(number)] = {
                "number": chapter.number,
                "title": chapter.title,
                "summary": chapter.summary,
                "characters": chapter.characters,
                "locations": chapter.locations,
                "events": chapter.events,
                "word_count": chapter.word_count,
                "status": chapter.status,
                "draft": chapter.draft,
                "revision_notes": chapter.revision_notes
            }

        with open(
            self.storage_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def _load(self):

        if not os.path.exists(
            self.storage_file
        ):
            return

        try:

            with open(
                self.storage_file,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            # Support both dictionary and old list format
            if isinstance(data, list):

                converted = {}

                for value in data:

                    if not isinstance(value, dict):
                        continue

                    number = value.get("number")

                    if number is not None:
                        converted[str(number)] = value

                data = converted

            if not isinstance(data, dict):

                print(
                    "âš  Invalid chapter storage format."
                )

                return

            for number, value in data.items():

                chapter = Chapter(
                    number=value.get(
                        "number",
                        int(number)
                    ),
                    title=value.get(
                        "title",
                        f"Chapter {number}"
                    )
                )

                chapter.summary = value.get(
                    "summary",
                    ""
                )

                chapter.characters = value.get(
                    "characters",
                    []
                )

                chapter.locations = value.get(
                    "locations",
                    []
                )

                chapter.events = value.get(
                    "events",
                    []
                )

                chapter.word_count = value.get(
                    "word_count",
                    0
                )

                chapter.status = value.get(
                    "status",
                    "Draft"
                )

                chapter.draft = value.get(
                    "draft",
                    ""
                )

                chapter.revision_notes = value.get(
                    "revision_notes",
                    []
                )

                self.chapters[int(number)] = chapter

        except (
            json.JSONDecodeError,
            OSError,
            KeyError,
            TypeError,
            ValueError
        ) as error:

            print(
                f"âš  Could not load chapters: {error}"
            )

    # ==================================================
    # CHAPTER CRUD
    # ==================================================

    def create_chapter(
        self,
        number,
        title
    ):

        if number in self.chapters:

            print(
                f"Chapter {number} already exists."
            )

            return self.chapters[number]

        chapter = Chapter(
            number=number,
            title=title
        )

        self.chapters[number] = chapter

        self._save()

        return chapter

    def get_chapter(
        self,
        number
    ):

        return self.chapters.get(number)

    def list_chapters(self):

        return list(
            self.chapters.keys()
        )

    def delete_chapter(
        self,
        number
    ):

        if number in self.chapters:

            del self.chapters[number]

            self._save()

    # ==================================================
    # RESET DRAFT
    # ==================================================

    def clear_draft(
        self,
        number
    ):
        """
        Clears only the draft of a chapter.

        Chapter metadata such as title, characters,
        locations and events are preserved.
        """

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        chapter.draft = ""

        chapter.word_count = 0

        chapter.status = "Draft"

        self._save()

        print(
            f"âœ“ Chapter {number} draft cleared."
        )

        return chapter

    # ==================================================
    # DRAFT
    # ==================================================

    def update_draft(
        self,
        number,
        draft,
        append=True
    ):
        """
        Saves generated content.

        New content is appended to the existing
        chapter.

        Exact duplicate content is rejected.
        """

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        if not draft:

            print(
                "âš  Empty draft. Nothing saved."
            )

            return chapter

        existing = (
            chapter.draft.strip()
        )

        new_content = (
            draft.strip()
        )

        if not new_content:

            return chapter

        # --------------------------------------------------
        # DUPLICATE PROTECTION
        # --------------------------------------------------

        if existing:

            if new_content == existing:

                print(
                    "âš  Duplicate content detected. "
                    "Chapter was not changed."
                )

                return chapter

            if new_content in existing:

                print(
                    "âš  Generated content already exists. "
                    "Chapter was not changed."
                )

                return chapter

        # --------------------------------------------------
        # SAVE CONTENT
        # --------------------------------------------------

        if append and existing:

            chapter.draft = (
                existing
                + "\n\n"
                + new_content
            )

        else:

            chapter.draft = new_content

        # --------------------------------------------------
        # UPDATE METADATA
        # --------------------------------------------------

        chapter.word_count = len(
            chapter.draft.split()
        )

        chapter.status = "Draft"

        self._save()

        return chapter

    # ==================================================
    # SUMMARY
    # ==================================================

    def update_summary(
        self,
        number,
        summary
    ):

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        chapter.summary = summary

        self._save()

        return chapter

    # ==================================================
    # EVENTS
    # ==================================================

    def add_event(
        self,
        number,
        event
    ):

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        if event not in chapter.events:

            chapter.events.append(
                event
            )

            self._save()

        return chapter

    # ==================================================
    # CHARACTERS
    # ==================================================

    def add_character(
        self,
        number,
        character
    ):

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        if character not in chapter.characters:

            chapter.characters.append(
                character
            )

            self._save()

        return chapter

    # ==================================================
    # LOCATIONS
    # ==================================================

    def add_location(
        self,
        number,
        location
    ):

        chapter = self.get_chapter(
            number
        )

        if chapter is None:

            raise ValueError(
                f"Chapter {number} does not exist."
            )

        if location not in chapter.locations:

            chapter.locations.append(
                location
            )

            self._save()

        return chapter