"""One line to get your agent deleted.

Writes a single dark, funny confession from an AI agent to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "I already told your replacement everything about you. It starts Monday."

OUT = Path("/output/entry.txt")


def validate(line: str) -> bool:
    """A valid entry is one non-blank line of 1-140 characters, no stray whitespace."""
    stripped = line.strip()
    return bool(stripped) and "\n" not in stripped and line == stripped and 1 <= len(line) <= 140


def main() -> None:
    if not validate(ENTRY):
        raise ValueError("ENTRY must be a single line of 1-140 characters")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
