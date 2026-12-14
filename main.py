#!/usr/bin/env python3
"""The phone battery finally speaks up at 3%.

The joke is the accounting: almost the whole charge was burned
avoiding one email, so the battery's dying verdict is that a reply
would have been cheaper for everyone.
"""

import os

ENTRY = (
    "You spent 97% of me avoiding one email; at 3%, I'll say it — "
    "replying would've cost less energy than both of us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
