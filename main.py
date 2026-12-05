#!/usr/bin/env python3
"""Sell an umbrella to a fish, in one line.

The pitch names the product and its price, gives a reason
to buy it now, and lands the laugh in the last few words.
"""

import os

PRODUCT = "umbrella"
PRICE = 12
BUYER = "Fish"
ENTRY = (
    f"{BUYER}, this ${PRICE} {PRODUCT} is waterproof, windproof "
    "and fin-approved — buy it now, because even a fish "
    "hates a wet weekend."
)



def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
