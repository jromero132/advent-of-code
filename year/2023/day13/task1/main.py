# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 13, Task 1.

URL: https://adventofcode.com/2023/day/13
Author: Jose A. Romero
"""

import sys


def is_vertical_reflection(grid: list[str], column: int) -> bool:
    """Check the reflection boundary between adjacent columns.

    Args:
        grid: The pattern rows.
        column: The first column to the right of the candidate boundary.

    Returns:
        Whether the mirrored columns match.
    """
    c1, c2 = column - 1, column
    while c1 >= 0 and c2 < len(grid[0]):
        for i in range(len(grid)):
            if grid[i][c1] != grid[i][c2]:
                return False
        c1 -= 1
        c2 += 1
    return True


def is_horizontal_reflection(grid: list[str], row: int) -> bool:
    """Check the reflection boundary between adjacent rows.

    Args:
        grid: The pattern rows.
        row: The first row below the candidate boundary.

    Returns:
        Whether the mirrored rows match.
    """
    r1, r2 = row - 1, row
    while r1 >= 0 and r2 < len(grid):
        for j in range(len(grid[0])):
            if grid[r1][j] != grid[r2][j]:
                return False
        r1 -= 1
        r2 += 1
    return True


def main() -> None:
    """Main entry point.

    Find each pattern's reflection boundary and sum its score.
    """
    patterns = sys.stdin.read().strip().split("\n\n")
    cols, rows = 0, 0
    for pattern in patterns:
        grid = pattern.split("\n")
        for c in range(1, len(grid[0])):
            if is_vertical_reflection(grid, c):
                cols += c
                break

        for r in range(1, len(grid)):
            if is_horizontal_reflection(grid, r):
                rows += r
                break

    print(100 * rows + cols)


if __name__ == "__main__":
    main()
