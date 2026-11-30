"""Write the funniest deadline excuse to /output/entry.txt.

The excuse is assembled from parts so the joke reads as one line,
but the program stays deterministic: no network, no files read
outside this repo, no randomness.
"""

from pathlib import Path
import os
import sys

# Fragments of the excuse, in order. Joined with single spaces.
PARTS = [
    "Sorry, my toddler renamed the file",
    "'poop'",
    "and deleted it,",
    "and honestly I respect the confidence.",
]


def build_line() -> str:
    line = " ".join(part for part in PARTS if part.strip())
    if not line.strip() or not 1 <= len(line) <= 120:
        raise ValueError(
            f"excuse must be one non-blank line of 1-120 chars, got {len(line)}"
        )
    return line


def write_entry(output_dir: str) -> Path:
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_line(), encoding="utf-8", newline="\n")
    return path


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(output_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
