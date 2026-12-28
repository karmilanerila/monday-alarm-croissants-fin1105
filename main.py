#!/usr/bin/env python3
"""Writes exactly one funny Monday excuse line (<=160 chars)."""
import os

LINE = (
    "Running late: my 6:30 alarm quit, my keys moved into the fridge, "
    "my patience resigned Sunday \u2014 ETA 9:07, apology croissants in custody."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
