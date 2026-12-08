#!/usr/bin/env python3
"""One bold line: crypto and AI, 2027.

Writes one original line to /output/entry.txt: a bold, specific,
plausible prediction about crypto and AI in 2027. Standard library
only, no network, no input files, deterministic: every run writes
the same bytes from any working directory.

The prediction compounds the two trends at the exact seam where
they meet: agents that need wallets, and the human gatekeeping
built to keep bots out.
"""

from pathlib import Path

# The prediction itself: bold, specific, falsifiable.
LINE = (
    "By December 2027, one in five new crypto wallets will belong "
    "to an AI agent that paid a human $0.40 to pass the CAPTCHA."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        raise ValueError("line must be one line of 1-200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
