#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio delaying its
biggest game yet again to /output/entry.txt.

The line is written as a straight-faced studio statement that quietly
falls apart: the game's own hero has unionised, the villain has signed
on as shop steward, and the union's first demand is the very thing the
studio is announcing — a later release date. The delay is no longer
something that happened to the studio; its own characters demanded it.
"""

import os
import sys

ENTRY = (
    "We are delaying the game again because our hero has unionised, "
    "our villain has joined as shop steward, and their first demand "
    "is a later release date."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the entry or raise if it breaks the gate rules."""
    text = text.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal full stop, none inside.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"entry invalid: {exc}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
