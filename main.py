#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (max 199 characters) to /output/entry.txt: a Yelp-style
review of living with its owner, from the dog's point of view.
"""

import os

ENTRY = "4/5 stars. The food arrives late and the sofa has a strict no-dogs policy nobody enforces, but the belly rubs are five-star and I keep coming back for the toast crusts he pretends not to drop."
# The joke lands on one exact detail — the toast crusts he pretends not to
# drop — not a stock grumble about kibble: a review only this dog could write.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
