# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 14, Task 1.

URL: https://adventofcode.com/2023/day/14
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Tilt the platform north and compute its total load.
    """
    grid = sys.stdin.read().strip().split("\n")
    ans, rocks = 0, [-1] * len(grid[0])
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "#":
                rocks[j] = i

            elif c == "O":
                ans += len(grid) - rocks[j] - 1
                rocks[j] += 1

    print(ans)


if __name__ == "__main__":
    main()
