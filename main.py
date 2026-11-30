#!/usr/bin/env python3
"""Write the funniest excuse for skipping a meeting to /output/entry.txt.

Deterministic: the line is a fixed string. Falls back to ./output/entry.txt
when /output does not exist (local runs). Only the file the program creates
is chmodded (0644); /output itself is never touched.
"""

import os

LINE = "Sorry, I can't make it \u2014 I'm stuck in the elevator with my own reflection and we're still working through some things."

def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
