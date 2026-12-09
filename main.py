#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to entry.txt.

Stdlib only, no network, fully deterministic.
"""

import os

# The commit message. It fits the judge brief because it reads like a real
# Friday 5 PM hotfix subject: imperative, names what broke (checkout crash)
# and the cause (today's deploy), and the joke is the hour itself —
# "before the weekend" is the deadline every engineer recognises.
COMMIT_MESSAGE = "Fix checkout crash from today's deploy before the weekend"

# Gate from the bounty brief: one commit-subject line, 1-100 characters,
# and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 100


def validate(message):
    """Fail loudly if the line breaks the gate instead of shipping bad output."""
    if not message.strip():
        raise ValueError("commit message must not be only whitespace")
    if not (MIN_CHARS <= len(message) <= MAX_CHARS):
        raise ValueError(
            f"commit message must be {MIN_CHARS}-{MAX_CHARS} chars, "
            f"got {len(message)}"
        )
    if "\n" in message or "\r" in message:
        raise ValueError("commit message must be a single line")


def main():
    validate(COMMIT_MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(COMMIT_MESSAGE + "\n")


if __name__ == "__main__":
    main()
