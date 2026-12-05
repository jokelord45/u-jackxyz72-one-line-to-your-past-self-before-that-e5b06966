#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single punchy sentence addressed to the author's past self
moments before a regretted trade to /output/entry.txt, the file the
sealed scorer gates (1-280 UTF-8 characters) and the judge reads.
"""

import os
import sys

ENTRY = (
    "Hey, past me — that 3 a.m. 100x long you're about to open isn't a "
    "Lambo, it's a liquidation notice in a costume; close the tab, buy "
    "spot instead, and go to sleep."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 280:
        print(f"entry is {len(line)} chars, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in line or not line.endswith("."):
        print("entry must be one sentence on a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm the file holds exactly the validated line:
    # a partial write must fail loudly instead of submitting a bad entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("entry.txt does not match the validated line", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
