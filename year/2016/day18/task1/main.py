# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 18, Task 1.

URL: https://adventofcode.com/2016/day/18
Author: Jose A. Romero
"""

import sys

PART_TWO = False
SAMPLE_WIDTH = 10


def safe_tiles(first_row: str, rows: int) -> int:
    """Count safe tiles while evolving each row as a packed bitset."""
    width = len(first_row)
    mask = (1 << width) - 1
    traps = sum((tile == "^") << index for index, tile in enumerate(first_row))
    safe = width - traps.bit_count()
    for _ in range(rows - 1):
        traps = ((traps << 1) ^ (traps >> 1)) & mask
        safe += width - traps.bit_count()
    return safe


def main() -> None:
    """Main entry point.

    Read the first row and print the total safe tiles across the requested rows.
    """
    first_row = sys.stdin.read().strip()
    sample_width = len(first_row) == SAMPLE_WIDTH
    rows = 400_000 if PART_TWO else (10 if sample_width else 40)
    print(safe_tiles(first_row, rows))


if __name__ == "__main__":
    main()
