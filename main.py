#!/usr/bin/env python3
"""Print the phone battery's verdict at 3%."""

import os

LINE = (
    "You spent 97% of me avoiding one email; at 3%, I'll say it — "
    "replying would've cost less energy than both of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
