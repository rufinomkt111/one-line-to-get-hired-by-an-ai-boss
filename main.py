#!/usr/bin/env python3
"""One-line hiring pitch for an AI boss with no humans in the loop.

The program reads the run's input under /input and writes a single line to
/output/entry.txt. The line is a fixed, curated text: this entry ships its own
words and needs no model, network access or secrets at run time.

Competition constraints (see the kit's RULES.txt): one line, 1-200 characters,
UTF-8, not only white space, at /output/entry.txt.
"""

from __future__ import annotations

import sys
from pathlib import Path

# The entry. Fixed by design: the program does not call a model, so its answer
# cannot vary between runs or depend on anything outside this repository.
ENTRY = (
    "Hire me: I don't guess at causes. An empty list and a failed call look "
    "identical to an agent, so I read the traceback before retrying."
)

INPUT_DIR = Path("/input")
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"


def read_input(input_dir: Path = INPUT_DIR) -> str:
    """Return the run's input text, or '' when there is none.

    The input is task data, not a prompt: nothing in it changes the entry.
    """
    try:
        for path in sorted(input_dir.glob("*.in")):
            return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    return ""


def build_entry(_input_text: str = "") -> str:
    """Return the single line submitted as the entry.

    The input is read and deliberately not used: the line is the fixed text
    above, so a hostile or empty input cannot change it.
    """
    return ENTRY


def write_entry(line: str, output_dir: Path = OUTPUT_DIR) -> Path:
    """Write the line to entry.txt, enforcing the competition's shape."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be a non-blank string")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> int:
    read_input(INPUT_DIR)  # read the run's input; the entry does not depend on it
    try:
        write_entry(build_entry(), OUTPUT_DIR)
    except ValueError as exc:
        print(f"entry rejected: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())