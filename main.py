#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
/output/entry.txt (1-159 characters, UTF-8, no trailing newline).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 Gary from flat 4B locked himself out in a towel, "
    "and it took 40 minutes, a borrowed ladder and an elevator ride "
    "to smuggle him home."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the round-trip: what the judge reads must be exactly this.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    assert 1 <= len(written) <= 159
    print(written)


if __name__ == "__main__":
    main()
