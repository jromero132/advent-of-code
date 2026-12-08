# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 6, Task 2.

URL: https://adventofcode.com/2024/day/6
Author: Jose A. Romero
"""

import sys


def get_travel(
    grid: list[str],
    origin: tuple[int, int],
    d: tuple[int, int],
    obj: tuple[int, int],
) -> tuple[bool, set[tuple[int, int]]]:
    """Simulate guard movement and detect a loop with an additional obstacle.

    This function takes an initial position and direction, moving through the grid while avoiding
    obstacles and tracking visited positions. It determines if the final position remains within
    the grid boundaries.

    Args:
        grid (list[str]): A 2D grid represented as a list of strings, where each string is a row.
        origin (tuple[int, int]): The starting coordinates in the grid as a tuple (row, column).
        d (tuple[int, int]): The initial direction of movement as a tuple (delta_row,
            delta_column).
        obj (tuple[int, int]): Coordinates of the additional obstacle.

    Returns:
        Whether the guard loops and the visited positions.

    """
    n, m = len(grid), len(grid[0])
    visited = set()
    positions = set()
    r, c = origin
    dr, dc = d
    while (r, c, dr, dc) not in visited:
        visited.add((r, c, dr, dc))
        positions.add((r, c))
        nr, nc = r + dr, c + dc
        if nr in (-1, n) or nc in (-1, m):
            return False, positions

        if (nr, nc) == obj or grid[nr][nc] == "#":
            dr, dc = dc, -dr

        else:
            r, c = nr, nc

    return True, positions


def main() -> None:
    """Main entry point.

    Count extra obstacle positions that cause the guard to loop.
    """
    grid = sys.stdin.read().splitlines()
    m = len(grid[0])
    r, c = 0, 0
    while grid[r][c] != "^":
        c += 1
        if c == m:
            r += 1
            c = 0

    # (-1, 0) because it starts facing up ; (-1, -1) is for no initial obstacle
    _, travel = get_travel(grid, (r, c), (-1, 0), (-1, -1))
    print(sum(get_travel(grid, (r, c), (-1, 0), (i, j))[0] for i, j in travel if (i, j) != (r, c)))


if __name__ == "__main__":
    main()
