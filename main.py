#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (<=199 chars): the review a cat would write about
its human's life choices, in the cat's own voice.
"""

import os

LINE = (
    "He traded his twenties for a job that pays in meetings, "
    "a girlfriend allergic to me, and rent he can't afford. "
    "The salmon budget: zero. Two stars."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
