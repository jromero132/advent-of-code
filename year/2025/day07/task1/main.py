# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 7, Task 1.

URL: https://adventofcode.com/2025/day/7
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Propagate beams through the manifold and count splitter activations.
    """
    grid = [f".{line}." for line in sys.stdin.read().splitlines()]
    n, m = len(grid), len(grid[0])

    ans = 0
    dp = [c == "S" for c in grid[0]]
    for i in range(1, n):
        new_row_dp = [False] * m
        for j in range(1, m):
            if grid[i][j] == "^" and dp[j]:
                new_row_dp[j - 1] = True
                new_row_dp[j + 1] = True
                ans += 1

            else:
                new_row_dp[j] |= dp[j]

        dp = new_row_dp

    print(ans)


if __name__ == "__main__":
    main()
