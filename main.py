#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

A small deterministic program that writes one line -- the funniest excuse
for skipping a meeting -- to /output/entry.txt, the path the make.fun gate
reads. Pure standard library, no network, no randomness, no arguments.
"""

from __future__ import annotations

import os
import sys

ENTRY = (
    "My laptop reported the meeting invite as phishing, "
    "so IT locked me out of it for my own protection."
)

# Recycled cliches the entry must never lean on.
BANNED_PHRASES = ("dog", "printer", "wi-fi", "wifi", "alarm", "traffic")

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text: str) -> None:
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError(f"entry leans on a banned cliche: {phrase!r}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt is not the entry")
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
