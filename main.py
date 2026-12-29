"""Keys locked inside: one-sentence excuse entry.

The program writes exactly one sentence to /output/entry.txt: the excuse
the keys themselves would make, in their own voice. The sealed scorer
accepts UTF-8 text of 1 to 200 characters, so the sentence is validated
against that gate before anything is written.
"""

from pathlib import Path

ENTRY = (
    "I'm a $4 house key, not a bottle opener—you pried open 31 beers "
    "with me on Saturday, so I'm staying inside tonight and you're "
    "sleeping in the car: retired."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return text unchanged when it passes the entry gate.

    The gate is UTF-8 text of 1 to 200 characters, not only white
    space, and the brief asks for one sentence only, so a line break
    anywhere in the text is rejected as well.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, one sentence")
    text.encode("utf-8")
    return text


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Validate the sentence and write it to path as UTF-8.

    The file holds the sentence exactly, with no trailing newline, so
    what the judge reads is the one line and nothing else. The parent
    directory is created first because the harness may hand over an
    /output that does not exist yet.
    """
    text = validate(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def main() -> None:
    """Write the entry sentence to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
