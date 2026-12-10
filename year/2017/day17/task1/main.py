# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 17, Task 1.

URL: https://adventofcode.com/2017/day/17
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Simulate the spinlock through 2017 insertions and print the value after 2017.
    """
    step_size = int(sys.stdin.read().strip())
    buffer = [0]
    position = 0
    for value in range(1, 2018):
        position = (position + step_size) % len(buffer) + 1
        buffer.insert(position, value)
    print(buffer[(buffer.index(2017) + 1) % len(buffer)])


if __name__ == "__main__":
    main()
