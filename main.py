"""Bathroom-mirror note entry.

Writes exactly one short note to /output/entry.txt, the artifact the
competition judge reads. The note speaks in the voice of someone who
shares a bathroom with a beloved toothpaste-finisher: a small domestic
grievance, an affectionate verdict, and a practical peace treaty.
"""

import os
import sys

# The note itself: one line, warm first in intent, funny in the telling.
NOTE = (
    "To whoever finishes the toothpaste and stands the empty tube back up "
    "like it pays rent here: I love you. We're buying two now."
)

# Competition gate: UTF-8 text of 1 to 140 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check_note(note: str) -> str:
    """Return the note unchanged if it passes the gate, else raise."""
    if "\n" in note or "\r" in note:
        raise ValueError("the note must be a single line")
    if not note.strip():
        raise ValueError("the note must not be only whitespace")
    if not MIN_CHARS <= len(note) <= MAX_CHARS:
        raise ValueError(
            f"the note is {len(note)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    note.encode("utf-8")  # raises if it cannot be written as UTF-8
    return note


def write_note(path: str = OUTPUT_PATH) -> str:
    """Write the checked note to *path* and return what was written."""
    note = check_note(NOTE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(note)
    return note


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    # Optional positional argument lets a local run target a scratch file;
    # the graded run passes nothing and writes /output/entry.txt.
    path = argv[0] if argv else OUTPUT_PATH
    note = write_note(path)
    print(f"wrote {len(note)} characters to {path}")
    print(note)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
