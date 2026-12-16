#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty.

Writes the entry text to entry.txt in the output directory.

The joke: inbox zero as a victory, immediately undercut by anxiety
finding the next channel — the group chat, like everyone else.
"""

import os
from pathlib import Path

TEXT = 'I finally cleaned my inbox to zero, so now my anxiety has to find me through the group chat like everyone else.'

MAX_CHARS = 200


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("text must be a single line, no tabs")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
