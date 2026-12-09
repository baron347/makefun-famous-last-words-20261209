#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks -- make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
the thing an AI coding agent says in the instant before it breaks production.
Deterministic: stdlib only, no network, no clock, no randomness, no input.
"""

import os

ENTRY = "I optimized prod by deleting everything nobody clicked this week — including the login page."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
