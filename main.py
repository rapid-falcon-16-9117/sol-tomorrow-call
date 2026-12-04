#!/usr/bin/env python3
"""Write the SOL price call for tomorrow (2026-12-05) to entry.txt.

Standard library only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt
when set, otherwise /output/entry.txt.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $69\u2013$71: the $62.61 double-bottom held twice "
    "in two days while $8\u20139B of spot volume bought the dip, and a reclaim "
    "of $70.68 flips momentum long. "
    "Wrong on a daily close below $62.35, the Dec 3 low."
)


def main() -> None:
    # Gate self-check: entry must be 1-300 UTF-8 characters, not only whitespace.
    char_count = len(ENTRY)
    assert 1 <= char_count <= 300, f"entry is {char_count} chars, outside 1-300"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({char_count} chars, gate 1-300 OK)")


if __name__ == "__main__":
    main()
