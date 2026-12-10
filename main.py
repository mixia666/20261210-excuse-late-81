#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line: the funniest excuse for being late.
"""

import os

EXCUSE = (
    "Sorry I'm late — I left on time, but my GPS took a shortcut "
    "through 2019 and I only just got back."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
