#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting.

Writes a single line — the excuse — to /output/entry.txt, exactly as the
bounty gate requires: UTF-8 text, 1 to 140 characters, nothing else.
"""

import os

EXCUSE = "Sorry, the neighbour's parrot does my voice now, so technically I'm already in the meeting."


def main():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
