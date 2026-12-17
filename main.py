"""Deterministic writer for the make.fun grandma-job bounty entry."""

import os

ENTRY = "I get paid to post soup pictures; strangers queue for soup."

OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARACTERS = 200
MAX_WORDS = 25


def validate_entry(text: str) -> None:
    """Reject entries that break the bounty's formatting rules."""
    if not text:
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"entry must be at most {MAX_CHARACTERS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")


def write_entry(directory: str, filename: str, text: str) -> str:
    """Write the entry verbatim and return the absolute output path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.abspath(os.path.join(directory, filename))
    with open(path, "w", encoding="utf-8", newline="") as output:
        output.write(text)
    return path


def main() -> None:
    validate_entry(ENTRY)
    write_entry(OUTPUT_DIRECTORY, OUTPUT_FILENAME, ENTRY)


if __name__ == "__main__":
    main()
