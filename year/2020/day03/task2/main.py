# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 3, Task 2.

URL: https://adventofcode.com/2020/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count trees for each specified slope and print the product.
    """
    grid = [line.strip() for line in sys.stdin]
    slopes = [(1, 1), (1, 3), (1, 5), (1, 7), (2, 1)]
    ans = 1
    for si, sj in slopes:
        trees, i, j = 0, 0, 0
        while i < len(grid):
            trees += grid[i][j] == "#"
            j = (j + sj) % len(grid[i])
            i += si

        ans *= trees
    print(ans)


if __name__ == "__main__":
    main()
