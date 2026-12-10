# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 17, Task 2.

URL: https://adventofcode.com/2017/day/17
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Track insertions after zero without storing the full fifty-million-value buffer.
    """
    step_size = int(sys.stdin.read().strip())
    position = 0
    value_after_zero = 0
    for value in range(1, 50_000_001):
        position = (position + step_size) % value + 1
        if position == 1:
            value_after_zero = value
    print(value_after_zero)


if __name__ == "__main__":
    main()
