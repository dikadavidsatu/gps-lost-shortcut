#!/usr/bin/env python3
"""gps-lost-shortcut: the funniest single line a GPS could say to a driver
who is completely lost. Writes exactly one line to /output/entry.txt."""

import os

LINE = (
    "Good news: I found a shortcut. It goes through a cornfield, "
    "a river, and what I believe is a wedding."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
