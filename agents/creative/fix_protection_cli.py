from pathlib import Path
import shutil

path = Path("writing/chapter_revision.py")
backup = Path("writing/chapter_revision.py.before_cli_protection.bak")

text = path.read_text(encoding="utf-8")

shutil.copy2(path, backup)

# ---------------------------------------------------------
# ADD CLI PROTECTION PARSER
# ---------------------------------------------------------

old = '''def main():

    if len(sys.argv) != 3:

        print()
        print("Usage:")
        print(
            "python -m writing.chapter_revision "
            "<input_file> <output_file>"
        )

        print()
        print("Example:")
        print(
            'python -m writing.chapter_revision '
            '"input.txt" '
            '"output\\\\revisions\\\\chapter_FINAL.txt"'
        )

        return

    input_file = sys.argv[1]

    output_file = sys.argv[2]

    engine = ChapterRevisionEngine()

    engine.run(
        input_file,
        output_file
    )
'''

new = '''def main():

    if len(sys.argv) < 3:

        print()
        print("Usage:")
        print(
            "python -m writing.chapter_revision "
            "<input_file> <output_file> "
            "[--protect 1,2,3]"
        )

        print()
        print("Examples:")
        print(
            'python -m writing.chapter_revision '
            '"input.txt" '
            '"output\\\\revisions\\\\chapter_FINAL.txt"'
        )

        print(
            'python -m writing.chapter_revision '
            '"input.txt" '
            '"output\\\\revisions\\\\chapter_FINAL.txt" '
            '--protect 5,12,18'
        )

        return

    input_file = sys.argv[1]

    output_file = sys.argv[2]

    protected_paragraphs = None

    # -----------------------------------------------------
    # OPTIONAL --protect ARGUMENT
    # -----------------------------------------------------

    if "--protect" in sys.argv:

        protect_index = sys.argv.index("--protect")

        if protect_index + 1 >= len(sys.argv):

            raise ValueError(
                "--protect requires paragraph numbers."
            )

        raw = sys.argv[
            protect_index + 1
        ].strip()

        if not raw:

            raise ValueError(
                "--protect cannot be empty."
            )

        try:

            protected_paragraphs = {
                int(value.strip())
                for value in raw.split(",")
                if value.strip()
            }

        except ValueError:

            raise ValueError(
                "Invalid --protect value. "
                "Use format: --protect 5,12,18"
            )

        if any(
            number <= 0
            for number in protected_paragraphs
        ):

            raise ValueError(
                "Protected paragraph numbers "
                "must be positive."
            )

    engine = ChapterRevisionEngine()

    engine.run(
        input_file,
        output_file,
        protected_paragraphs=protected_paragraphs
    )
'''

if old not in text:
    raise RuntimeError(
        "Could not find the existing main() block."
    )

text = text.replace(
    old,
    new,
    1
)

path.write_text(
    text,
    encoding="utf-8"
)

print("=" * 70)
print("CLI PROTECTION SUPPORT ADDED")
print("=" * 70)
print()
print("Backup:")
print(backup)
print()
print("Updated:")
print(path)
print()
print("Supported syntax:")
print(
    'python -m writing.chapter_revision '
    '"input.txt" "output.txt" --protect 5,12,18'
)
print()
print("SUCCESS")