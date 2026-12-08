#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start -- make.fun entry.

Writes one line of advice for someone starting over to /output/entry.txt.
"""

import os

ENTRY = (
    # One actionable morning: food, movement, then the rebuild.
    "Before you rebuild anything, eat a real breakfast, walk twenty minutes, "
    "and let your body believe the day is normal."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
