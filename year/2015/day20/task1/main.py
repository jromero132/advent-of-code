# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 20, Task 1.

URL: https://adventofcode.com/2015/day/20
Author: Jose A. Romero
"""

import sys
from array import array


def first_house(target: int) -> int:
    """Return the first house receiving at least ``target`` presents."""
    multiplier = 10
    limit = target // multiplier + 1
    presents = array("I", [0]) * (limit + 1)
    for elf in range(1, limit + 1):
        for house in range(elf, limit + 1, elf):
            presents[house] += elf * multiplier
    return next(house for house in range(1, limit + 1) if presents[house] >= target)


def main() -> None:
    """Main entry point.

    Find the first house to receive at least the requested presents.
    """
    print(first_house(int(sys.stdin.read())))


if __name__ == "__main__":
    main()
