# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 11, Task 1.

URL: https://adventofcode.com/2021/day/11
Author: Jose A. Romero
"""

import sys

FLASH_AT = 10


def step(grid: list[list[int]]) -> int:
    """Increase energy and propagate all flashes for one step.

    Args:
        grid: The energy levels, updated in place.

    Returns:
        The number of octopuses that flash.
    """
    height, width = len(grid), len(grid[0])
    pending = []
    for r in range(height):
        for c in range(width):
            grid[r][c] += 1
            if grid[r][c] == FLASH_AT:
                pending.append((r, c))

    flashes = 0
    while pending:
        r, c = pending.pop()
        flashes += 1
        for nr in range(max(0, r - 1), min(height, r + 2)):
            for nc in range(max(0, c - 1), min(width, c + 2)):
                if (nr, nc) != (r, c):
                    grid[nr][nc] += 1
                    if grid[nr][nc] == FLASH_AT:
                        pending.append((nr, nc))

    for row in grid:
        row[:] = [0 if energy >= FLASH_AT else energy for energy in row]

    return flashes


def main() -> None:
    """Main entry point.

    Simulate one hundred steps and print the total number of flashes.
    """
    grid = [[int(tile) for tile in line.strip()] for line in sys.stdin if line.strip()]
    print(sum(step(grid) for _ in range(100)))


if __name__ == "__main__":
    main()
