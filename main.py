#!/usr/bin/env python3
"""Charm the Commuter: Forecast a City That Isn't entry.

When run, writes a single original one-line weather forecast for a city
that does not exist to /output/entry.txt. The output is fully
deterministic: the same line, byte for byte, on every run. The joke works
because the forecast keeps the straight broadcast rhythm while slipping
in two commuter truths: a 40% chance of spontaneous dancing, and a bus
that only arrives the moment you stop checking for it.
"""

import os

ENTRY = "In Wobbleton today: sunny spells, a 40% chance of spontaneous dancing, and your bus arriving exactly when you stop checking."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
