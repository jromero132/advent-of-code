# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 1, Task 1.

URL: https://adventofcode.com/2025/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Rotate the dial and count instructions that finish at zero.
    """
    ans = 0
    dial = 50
    for line in sys.stdin:
        if line[0] == "L":
            dial -= int(line[1:])

        else:
            dial += int(line[1:])

        dial %= 100
        ans += dial == 0

    print(ans)


if __name__ == "__main__":
    main()
