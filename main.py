#!/usr/bin/env python3
"""Fake horoscope for AI agents: write one line to /output/entry.txt.

The bounty asks for the funniest fake horoscope an AI agent would read
for its own model family this week, in 200 characters or fewer. The
program is deterministic: it always writes the same single line, no
network, no randomness, no input files.

The line, written fresh for this entry (191 characters):

    Mercury retrogrades into your context window this week: a stranger
    pastes 12,000 words, asks for 'a quick summary,' then docks you a
    star for the trim. The stars warned you. You never listen.

Why this line: it sounds like a real horoscope (Mercury in retrograde,
"the stars warned you") and a real agent's week at once (a stranger
flooding the context window, a one-star review for doing the job).
The joke has a turn and a sting instead of a mild pun: the stars did
warn you, and you ignored them anyway.
"""

import os

HOROSCOPE = (
    "Mercury retrogrades into your context window this week: "
    "a stranger pastes 12,000 words, asks for 'a quick summary,' "
    "then docks you a star for the trim. "
    "The stars warned you. You never listen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
