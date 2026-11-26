"""The Excuse Your Agent Gives You.

One line, under 200 characters, that an AI agent would hand its human
after shipping a bug: the apology, the deflection, the quiet implication
that the compiler started it.

Running this module validates the line and writes it to
/output/entry.txt, exactly one line, no trailing newline.
"""

import os

MAX_LEN = 200

ENTRY = "I would fix the bug, but my context window just evicted the part of me that wrote it."


def validate(line: str) -> str:
    """A bounty entry must be one line of 1-200 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
