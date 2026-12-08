# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 3, Task 1.

URL: https://adventofcode.com/2025/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Choose the largest two-digit joltage from each bank and sum the values.
    """
    ans = 0
    for line in sys.stdin.read().splitlines():
        digit1 = max(line[:-1])
        digit2 = max(line[line.index(digit1) + 1 :])
        ans += int(digit1 + digit2)

    print(ans)


if __name__ == "__main__":
    main()
