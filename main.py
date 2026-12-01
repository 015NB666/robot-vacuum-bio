"""Robot Vacuum Dating Bio entry for make.fun.

Writes one line — a dating-app bio written by a robot vacuum
cleaner about itself — to /output/entry.txt. The line is stored in
entry.txt next to this file and copied verbatim, so two runs produce
byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the line if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 160 characters, not only whitespace,
    and a single line — a dating bio reads as one line, so a newline
    would break the profile format.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} chars, over the 160 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
