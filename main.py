#!/usr/bin/env python3
"""The phone battery delivers its verdict at 3%.

The accounting is the joke: a stranger's proposal got filmed, four
calls from Mum got ignored, and the last light was spent checking
for a text that never came.
"""

import os

ENTRY = (
    "3% left. You filmed a stranger's proposal, ignored your mum's "
    "four calls, and used my last light to check if he texted back. "
    "He hasn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
