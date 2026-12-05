#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (max 140 characters) to /output/entry.txt: the pettiest
thing a piece of software has ever done to a person. No input, no network,
no secrets -- the line is baked in, deterministic, and always the same.
"""

import os

LINE = "The app logged me out, then emailed me to ask why I hadn't been around lately."

# The bounty gate: the written text must be 1-140 characters of UTF-8.
MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(LINE)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
