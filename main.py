#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

A tiny program for the make.fun bounty of the same name. It writes exactly
one mouth-watering plain-text sentence (maximum 180 characters) describing
the single best real-world upgrade to turn a packet of instant noodles into
a restaurant-grade bowl.

The sentence is a constant. The program is deterministic, uses only the
Python standard library, and performs no network access.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The sentence is written, with no trailing newline, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default output directory: /output).
"""

import os

# The entry: one sentence, one upgrade, vivid and appetizing.
# A jammy soft-boiled egg: its golden yolk melts into the broth and turns a
# humble packet of instant noodles into a silky, restaurant-grade bowl.
SENTENCE = (
    "Crack a jammy soft-boiled egg over the steaming noodles so its golden "
    "yolk melts into the broth, turning a humble packet into a silky, "
    "restaurant-grade bowl."
)

MAX_LENGTH = 180
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    """Return the output directory from the environment, or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(sentence: str) -> None:
    """Check the sentence obeys the competition's rules."""
    if not sentence:
        raise ValueError("sentence must not be empty")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if len(sentence) > MAX_LENGTH:
        raise ValueError(
            f"sentence is {len(sentence)} characters, over the "
            f"{MAX_LENGTH}-character limit"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in sentence for mark in ("!", "?")):
        raise ValueError("entry must be exactly one sentence, no extra terminators")


def main() -> None:
    """Validate the sentence and write it to <outdir>/entry.txt."""
    validate(SENTENCE)
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
