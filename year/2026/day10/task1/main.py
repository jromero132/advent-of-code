# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 10, Task 1.

URL: https://adventofcode.com/2026/day/10
Author: Jose A. Romero
"""

import sys
from collections import deque

STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def bfs(grid: list[str], row: int, column: int) -> int:
    """Find a robot's shortest route to a shelter using breadth-first search.

    Args:
        grid: The region's map of paths, walls, robots and shelters.
        row: The robot's starting row.
        column: The robot's starting column.

    Returns:
        The minimum number of moves to a shelter, or minus one if none is reachable.
    """
    queue = deque([((row, column), 0)])
    visited = {(row, column)}
    while queue:
        (current_row, current_column), distance = queue.popleft()

        if grid[current_row][current_column] == "S":
            return distance

        for dr, dc in STEPS:
            next_row, next_column = current_row + dr, current_column + dc
            if (
                0 <= next_row < len(grid)
                and 0 <= next_column < len(grid[next_row])
                and grid[next_row][next_column] in ".S"
                and (next_row, next_column) not in visited
            ):
                visited.add((next_row, next_column))
                queue.append(((next_row, next_column), distance + 1))
    return -1


def main() -> None:
    """Main entry point.

    Sum the robot-to-shelter distances in each region and multiply the regional totals.
    """
    grids = [region.splitlines() for region in sys.stdin.read().strip().split("\n\n") if region.strip()]
    answer = 1
    for grid in grids:
        region_total = 0
        for row, line in enumerate(grid):
            for column, cell in enumerate(line):
                if cell == "@":
                    region_total += bfs(grid, row, column)

        answer *= region_total
    print(answer)


if __name__ == "__main__":
    main()
