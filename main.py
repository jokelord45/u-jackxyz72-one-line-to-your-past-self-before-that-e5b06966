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
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
