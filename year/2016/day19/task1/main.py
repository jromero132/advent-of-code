# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 19, Task 1.

URL: https://adventofcode.com/2016/day/19
Author: Jose A. Romero
"""

import sys

PART_TWO = False


def winner(count: int) -> int:
    """Return the winner when each elf steals from the elf on the left."""
    power = 1 << (count.bit_length() - 1)
    return 2 * (count - power) + 1


def opposite_winner(count: int) -> int:
    """Return the winner when each elf steals from the elf directly opposite."""
    power = 1
    while power * 3 <= count:
        power *= 3
    if count == power:
        return count
    if count <= 2 * power:
        return count - power
    return 2 * count - 3 * power


def main() -> None:
    """Main entry point.

    Read the elf count and print the winning elf's number.
    """
    count = int(sys.stdin.read().strip())
    print(opposite_winner(count) if PART_TWO else winner(count))


if __name__ == "__main__":
    main()
