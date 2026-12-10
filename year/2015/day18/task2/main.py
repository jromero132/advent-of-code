# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 18, Task 2.

URL: https://adventofcode.com/2015/day/18
Author: Jose A. Romero
"""

import sys

SAMPLE_GRID_SIZE = 6
BIRTH_COUNT = 3
SURVIVAL_COUNTS = {2, 3}


def simulate(grid: list[str], steps: int) -> int:
    """Return the number of lit lights with the four corners stuck on."""
    height, width = len(grid), len(grid[0])
    corners = {
        (0, 0),
        (0, width - 1),
        (height - 1, 0),
        (height - 1, width - 1),
    }
    lights = {
        (row, column) for row, line in enumerate(grid) for column, cell in enumerate(line) if cell == "#"
    } | corners
    for _ in range(steps):
        updated = set()
        for row in range(height):
            for column in range(width):
                neighbors = sum(
                    (row + dr, column + dc) in lights for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr or dc)
                )
                if neighbors == BIRTH_COUNT or (neighbors in SURVIVAL_COUNTS and (row, column) in lights):
                    updated.add((row, column))
        lights = updated | corners
    return len(lights)


def main() -> None:
    """Main entry point.

    Simulate the grid with its four corner lights stuck on.
    """
    grid = sys.stdin.read().splitlines()
    print(simulate(grid, 5 if len(grid) == SAMPLE_GRID_SIZE else 100))


if __name__ == "__main__":
    main()
