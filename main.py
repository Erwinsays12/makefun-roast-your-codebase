#!/usr/bin/env python3
"""Roast Your Codebase in One Line -- writes one roast to /output/entry.txt.

The roast is a fixed, hand-written line (no randomness, no clock, no
network), so every run produces byte-identical output.
"""

import os

ROAST = (
    "There's a function called doStuffFinal_v2_REAL that calls "
    "doStuffFinal_v2, which calls doStuff, which calls a prayer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
