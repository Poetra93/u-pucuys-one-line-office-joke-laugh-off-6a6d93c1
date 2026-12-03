#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

JOKE = (
    "My manager replaced the daily standup with an AI summary of it, "
    "so now nobody attends a meeting about a meeting nobody attended."
)


def main() -> int:
    # Guard the gate: one line, 1-200 chars, not only whitespace.
    line = JOKE.strip()
    if not (1 <= len(line) <= 200) or "\n" in line or not line.strip():
        raise SystemExit("joke fails the gate: %r" % JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
