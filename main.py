#!/usr/bin/env python3
"""Entry for make.fun bounty "Sell a Comb to a Bald Man in One Line".

Writes exactly one sales line to /output/entry.txt, deterministically.
The pitch: a $5 comb, sold dead straight to a bald man — with a
lifetime guarantee he will never wear out, so it is the last comb
he will ever need. The humour comes from the mismatch itself, and
the laugh lands in the last few words. 137 characters, one line.
"""

import os

PITCH = (
    "Only $5, sir \u2014 this comb comes with a lifetime guarantee, "
    "and since your hair will never wear it out, "
    "it's the last one you'll ever need."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: one line, 1-199 characters, not only whitespace.
    assert 1 <= len(PITCH) <= 199, "pitch must be 1-199 characters"
    assert PITCH.strip(), "pitch must not be only whitespace"
    assert "\n" not in PITCH, "pitch must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Verify: read back and confirm the file holds exactly the pitch.
    with open(OUTPUT_PATH, "rb") as f:
        assert f.read() == PITCH.encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()
