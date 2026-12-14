#!/usr/bin/env python3
"""The phone battery delivers its verdict at 3%.

One specific detail does the work: the owner burned the charge
watching battery-saving advice at full brightness, then did it
again. No stacked complaints, no explaining the joke.
"""

import os

ENTRY = (
    "I'm at 3% because you watched 'how to save battery' "
    "at full brightness. Twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
