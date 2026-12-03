#!/usr/bin/env python3
"""The One-Line Laugh-Off: write one funny line to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "You wait 40 minutes in line, reach the front, and the cashier "
    "points at the sign that says this line closed 39 minutes ago."
)


def main() -> None:
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.mkdir(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
