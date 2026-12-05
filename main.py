#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Sell a Comb to a Bald Man in One Line'.

Writes a single sales line, of at most 199 characters, to /output/entry.txt.
"""

import os

ENTRY = "Fish, this $12 umbrella keeps you dry in any weather \u2014 buy it now, because even underwater, nobody likes a soggy fin."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
