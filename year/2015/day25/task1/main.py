# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 25, Task 1.

URL: https://adventofcode.com/2015/day/25
Author: Jose A. Romero
"""

import re
import sys

MODULUS = 33_554_393


def code_at(row: int, column: int) -> int:
    """Return the code at one-based row and column coordinates."""
    diagonal = row + column - 1
    index = diagonal * (diagonal - 1) // 2 + column
    return 20_151_125 * pow(252_533, index - 1, MODULUS) % MODULUS


def main() -> None:
    """Main entry point.

    Read the code at the requested row and column in the grid.
    """
    row, column = map(int, re.findall(r"\d+", sys.stdin.read()))
    print(code_at(row, column))


if __name__ == "__main__":
    main()
