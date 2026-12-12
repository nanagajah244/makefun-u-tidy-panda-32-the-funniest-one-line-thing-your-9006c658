#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes exactly one line -- the laptop's last words at 1% battery,
screen flickering, fan screaming -- to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = "1% battery, screen flickering, fan screaming. Tell my 47 tabs I never read them."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-120
# characters, not only whitespace. Fail loudly here rather than
# ever writing an invalid entry.
assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write the line exactly, with no trailing newline, so the file
    # holds precisely the entry (80 bytes) and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
