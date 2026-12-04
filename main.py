#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline -- the headline from crypto's last day --
to /output/entry.txt, and prints it to stdout.

Pure Python standard library. No network, no randomness, no clock:
the output is identical on every run.
"""

import os

HEADLINE = (
    "CRYPTO DIES AT 17: AFTER PROMISING TO REPLACE MONEY, IT LEAVES "
    "BEHIND 21 MILLION WORTHLESS COINS AND A GROUP CHAT STILL "
    "SHOUTING 'HODL'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    print(HEADLINE)


if __name__ == "__main__":
    main()
