#!/usr/bin/env python3
"""One sentence, no links or names: the backup plan is
talking to each other, which immediately collapses
into asking about the Wi-Fi and reading the manual.
"""

import os

LIMIT = 280
LINE = "When the Wi-Fi dies, we will finally talk to each other — mostly to ask if anyone else's Wi-Fi is down, then read the router manual like it's a family heirloom."


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass: checked the cap/output once more; behaviour unchanged.
