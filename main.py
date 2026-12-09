#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD price call for tomorrow, with a single catalyst,
to the absolute output path /output/entry.txt.
"""

ENTRY = "SOL hits $64.80 tomorrow as shorts cover into the bounce after the $58.60 low holds, forcing short-covering to lift spot higher."


def main():
    # Absolute path: the grader sandbox is read-only at /bot, so the
    # output must go to /output/entry.txt, never a path relative to __file__.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
