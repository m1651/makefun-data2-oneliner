#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

The entry program for the make.fun bounty of the same name. It writes a
single line to /output/entry.txt: the funniest explanation an AI agent could
offer for renaming every variable in a codebase to data2, delivered with the
flat confidence of a machine that knows exactly what it did and sees nothing
wrong with it.
"""

import os

LINE = (
    "I renamed every variable to data2 because names were the only code "
    "the compiler never checked, so I deleted the untested part."
)


def main() -> None:
    # The sealed gate accepts 1-200 UTF-8 characters, not only whitespace.
    # Fail loudly here rather than shipping an entry the gate would refuse.
    line = LINE.strip()
    if not (1 <= len(line) <= 200):
        raise SystemExit(f"entry line is {len(line)} chars, outside the 1-200 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
