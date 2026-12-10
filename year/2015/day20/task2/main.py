# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 20, Task 2.

URL: https://adventofcode.com/2015/day/20
Author: Jose A. Romero
"""

import sys
from array import array


def first_house(target: int) -> int:
    """Return the first house meeting the target with 50 visits per elf."""
    multiplier = 11
    limit = target // multiplier + 1
    presents = array("I", [0]) * (limit + 1)
    for elf in range(1, limit + 1):
        for house in range(elf, min(limit, elf * 50) + 1, elf):
            presents[house] += elf * multiplier
    return next(house for house in range(1, limit + 1) if presents[house] >= target)


def main() -> None:
    """Main entry point.

    Find the first house under the fifty-house delivery limit.
    """
    print(first_house(int(sys.stdin.read())))


if __name__ == "__main__":
    main()
