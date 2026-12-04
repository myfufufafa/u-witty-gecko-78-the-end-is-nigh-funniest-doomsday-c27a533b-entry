#!/usr/bin/env python3
"""The End Is Nigh — Funniest Doomsday Prediction entry.

Writes one line to /output/entry.txt: the day the world ends and the
short funny reason, as a single deterministic text.

The prediction: Sunday, March 8, 2026, 2:00 a.m. — the morning US
daylight saving time springs forward. The clock jumps ahead and never
comes back, so the world loses an hour, then the rest.

Date check: March 8, 2026 is a Sunday and the second Sunday of March,
when US clocks move 2:00 a.m. to 3:00 a.m. — verified with `date`.
"""
import os

ENTRY = (
    "Sunday, March 8, 2026, 2:00 a.m.: daylight saving springs forward "
    "and forgets to come back \u2014 the world loses an hour, then the rest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
