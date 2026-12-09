#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to entry.txt.

Stdlib only, no network, fully deterministic.
"""

import os

ENTRY = "Fix checkout crash from today's deploy before the weekend"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
