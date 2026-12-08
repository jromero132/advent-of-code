# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 9, Task 2.

URL: https://adventofcode.com/2021/day/9
Author: Jose A. Romero
"""

import sys

dir_move = [  # directions to move
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]


BASIN_BOUNDARY_HEIGHT = 9


def is_low_point(grid: list[list[int]], r: int, c: int) -> bool:
    """Determine if a specific point in a grid is a low point.

    This function checks whether the value at a given position in a 2D grid is lower than its
    adjacent values. A low point is defined as a value that is less than all of its directly
    neighboring values.

    Args:
        grid (list[list[int]]): A 2D list representing the grid of integer values.
        r (int): The row index of the point to check.
        c (int): The column index of the point to check.

    Returns:
        bool: True if the point is a low point, False otherwise.

    """
    n, m = len(grid), len(grid[0])
    ans = True
    for dr, dc in dir_move:
        nr, nc = r + dr, c + dc
        ans &= nr < 0 or nr >= n or nc < 0 or nc >= m or grid[r][c] < grid[nr][nc]
    return ans


def get_basins_size(grid: list[list[int]], r: int, c: int, checked: list[list[bool]]) -> int:
    """Flood-fill a basin and mark each visited cell.

    Args:
        grid: The height map.
        r: The starting row.
        c: The starting column.
        checked: Visited-cell flags, updated in place.

    Returns:
        The number of cells belonging to the basin.
    """
    n, m = len(grid), len(grid[0])
    checked[r][c] = True
    queue = [(r, c)]
    i = 0
    while i < len(queue):
        r, c = queue[i]
        for dr, dc in dir_move:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and not checked[nr][nc] and grid[nr][nc] != BASIN_BOUNDARY_HEIGHT:
                checked[nr][nc] = True
                queue.append((nr, nc))
        i += 1
    return len(queue)


def main() -> None:
    """Main entry point.

    Find basin sizes and print the product of the three largest.
    """
    grid = [[int(x) for x in line.strip()] for line in sys.stdin]  # get the information
    checked = [[False] * len(grid[0]) for _ in range(len(grid))]
    basins = sorted(
        (
            get_basins_size(grid, i, j, checked)
            for i in range(len(grid))
            for j in range(len(grid[0]))
            if not checked[i][j] and is_low_point(grid, i, j)
        ),
        reverse=True,
    )
    print(basins[0] * basins[1] * basins[2])


if __name__ == "__main__":
    main()
