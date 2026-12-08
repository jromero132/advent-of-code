# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 1, Task 2.

URL: https://adventofcode.com/2025/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count every zero crossing while following the dial rotations.
    """
    ans = 0
    dial = 50
    for line in sys.stdin:
        num = int(line[1:])

        if line[0] == "L":
            ans += abs(dial - num) // 100 + (dial != 0 and dial <= num)
            dial = (dial - num) % 100

        else:
            ans += (dial + num) // 100
            dial = (dial + num) % 100

    print(ans)


if __name__ == "__main__":
    main()
