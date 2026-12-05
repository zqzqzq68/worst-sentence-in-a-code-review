#!/usr/bin/env python3
"""Write the entry for make.fun's "The Worst Sentence in a Code Review".

The bounty asks for one line: the single worst sentence someone could
hear in a code review, said as the line itself, with no setup and no
explanation. This program writes that line to /output/entry.txt, where
the program/v1 harness reads it for judging.
"""

import os
import sys

ENTRY = "The test you deleted was the only one that would have caught this, and it just caught it in production."

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 280


def entry_line():
    """Return the entry line, exactly as it should be judged."""
    return ENTRY


def validate(line):
    """Check the line against the bounty gate: 1-280 chars, one line."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the 280 limit")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if not line.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")
    return line.strip()


def write_entry(path):
    """Write the validated entry line to path, creating folders as needed."""
    line = validate(entry_line())
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return line


def main(argv):
    """Run the entry writer; an optional argument overrides the output path."""
    path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    line = write_entry(path)
    print(f"Wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
