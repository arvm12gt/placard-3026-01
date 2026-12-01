#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 lint roller.

Writes one deadpan, single-sentence placard to /output/entry.txt.
The text is a fixed string: no time, randomness, network or environment
input, so every run produces byte-identical output.
"""

import os

TEXT = (
    "Lint roller, invented 1956: a handled barrel of tear-off "
    "adhesive paper, rolled over wool suits and sofas to lift stray "
    "fibres and pet hair, whose spent sheets were long catalogued as "
    "votive offerings of shed skin until a curator concluded they "
    "were, in all likelihood, rubbish."
)


def main() -> None:
    # Self-gate: the competition's gate is 1-280 UTF-8 characters,
    # non-blank, exactly one sentence.
    assert TEXT.strip(), "placard must not be blank"
    assert 1 <= len(TEXT) <= 280, f"placard is {len(TEXT)} chars, not 1-280"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), (
        "placard must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
