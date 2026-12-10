# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 22, Task 1.

URL: https://adventofcode.com/2018/day/22
Author: Jose A. Romero
"""

import re
import sys
from functools import cache


def main() -> None:
    """Main entry point.

    Sum the risk levels in the rectangle from the cave mouth to the target.
    """
    depth, target_x, target_y = map(int, re.findall(r"\d+", sys.stdin.read()))

    @cache
    def erosion(x: int, y: int) -> int:
        if (x, y) in ((0, 0), (target_x, target_y)):
            geological = 0
        elif y == 0:
            geological = x * 16807
        elif x == 0:
            geological = y * 48271
        else:
            geological = erosion(x - 1, y) * erosion(x, y - 1)
        return (geological + depth) % 20183

    print(sum(erosion(x, y) % 3 for y in range(target_y + 1) for x in range(target_x + 1)))


if __name__ == "__main__":
    main()
