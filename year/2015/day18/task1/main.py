# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 18, Task 1.

URL: https://adventofcode.com/2015/day/18
Author: Jose A. Romero
"""

import sys

SAMPLE_GRID_SIZE = 6
BIRTH_COUNT = 3
SURVIVAL_COUNTS = {2, 3}


def simulate(grid: list[str], steps: int) -> int:
    """Return the number of lit lights after the requested generations."""
    height, width = len(grid), len(grid[0])
    lights = {(row, column) for row, line in enumerate(grid) for column, cell in enumerate(line) if cell == "#"}
    for _ in range(steps):
        updated = set()
        for row in range(height):
            for column in range(width):
                neighbors = sum(
                    (row + dr, column + dc) in lights for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr or dc)
                )
                if neighbors == BIRTH_COUNT or (neighbors in SURVIVAL_COUNTS and (row, column) in lights):
                    updated.add((row, column))
        lights = updated
    return len(lights)


def main() -> None:
    """Main entry point.

    Simulate the animated light grid and count the lights left on.
    """
    grid = sys.stdin.read().splitlines()
    steps = 4 if len(grid) == SAMPLE_GRID_SIZE else 100
    print(simulate(grid, steps))


if __name__ == "__main__":
    main()
