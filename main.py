#!/usr/bin/env python3
"""Write one line to /output/entry.txt: a cat's name and why it is called that.

Deterministic, standard library only. The line is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = (
    "Pickle \u2014 he fell headfirst into an open pickle jar the day we "
    "brought him home, and sat in it for an hour like it was his throne."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate: 1-280 chars, one line, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
