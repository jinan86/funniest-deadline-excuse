"""Write the funniest deadline excuse to /output/entry.txt.

Deterministic, no network, no files read outside this repo.
"""

import os
import sys

LINE = "Sorry, my toddler renamed the file 'poop' and deleted it, and honestly I respect the confidence."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
    sys.exit(0)
