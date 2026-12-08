# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 3, Task 1.

URL: https://adventofcode.com/2020/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Traverse the map along the specified slope and count trees.
    """
    grid = [line.strip() for line in sys.stdin]
    slope = (1, 3)
    ans, i, j = 0, 0, 0
    while i < len(grid):
        ans += grid[i][j] == "#"
        j = (j + slope[1]) % len(grid[i])
        i += slope[0]

    print(ans)


if __name__ == "__main__":
    main()
