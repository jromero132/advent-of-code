# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 4, Task 1.

URL: https://adventofcode.com/2025/day/4
Author: Jose A. Romero
"""

import sys

ACCESSIBLE_NEIGHBORHOOD_LIMIT = 5


def main() -> None:
    """Main entry point.

    Count paper rolls with fewer than the required number of occupied neighbors.
    """
    grid = sys.stdin.read().splitlines()

    n, m = len(grid), len(grid[0])
    ans = 0

    for i in range(n):
        for j in range(m):
            if grid[i][j] == "@":
                cnt = 0
                for di in range(-1, 2, 1):
                    for dj in range(-1, 2, 1):
                        cnt += (0 <= i + di < n) and (0 <= j + dj < m) and grid[i + di][j + dj] == "@"

                ans += (
                    cnt < ACCESSIBLE_NEIGHBORHOOD_LIMIT
                )  # It should be less than 5 because when di = dj = 0 then it counts itself :)
    print(ans)


if __name__ == "__main__":
    main()
