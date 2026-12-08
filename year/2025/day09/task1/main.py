# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 9, Task 1.

URL: https://adventofcode.com/2025/day/9
Author: Jose A. Romero
"""

import sys
from itertools import product


def main() -> None:
    """Main entry point.

    Find the largest rectangle with two opposite corners at listed tiles.
    """
    points = [tuple(map(int, line.split(","))) for line in sys.stdin.read().splitlines()]

    ans = 0
    for (x1, y1), (x2, y2) in product(points, points):
        ans = max(ans, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))

    print(ans)


if __name__ == "__main__":
    main()
