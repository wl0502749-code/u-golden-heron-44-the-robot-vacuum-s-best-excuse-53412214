#!/usr/bin/env python3
"""The Robot Vacuum's Best Excuse.

Writes one line -- the funniest excuse a robot vacuum gives for
missing a spot, 140 characters or fewer -- to /output/entry.txt.
Fully deterministic: the same line on every run.
"""

import os

EXCUSE = (
    "My cliff sensor saw the rug fringe, screamed 'STAIRS!', "
    "and frankly I trust it with my life. That corner can stay dirty."
)


def main() -> None:
    if not (1 <= len(EXCUSE) <= 140):
        raise ValueError(f"excuse is {len(EXCUSE)} characters, must be 1-140")
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()
