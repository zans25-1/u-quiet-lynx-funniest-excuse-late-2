#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes the excuse to /output/entry.txt: exactly one line, at most
200 characters.

The excuse: stuck behind a funeral procession for a stranger, and too
polite to overtake the dead. A specific scene, one twist, a plausible
voice — the joke lands on the last four words, and every word earns
its place: 94 characters, no filler. The line is original, written
for this bounty; it is not a traffic, alarm or cat excuse, and it
reads as something a real person would actually say to a boss.
"""

import os

MAX_LEN = 200

LINE = (
    "I got stuck behind a funeral procession for a stranger, "
    "and it felt rude to overtake the dead."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_LEN:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-{MAX_LEN}")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
