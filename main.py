#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
Standard library only, no network, fully deterministic: the same line
is written on every run.
"""

import os

ENTRY = "I'm off until Monday, answering email at the speed of a garden snail on holiday. Be kind to my inbox while I'm gone."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
