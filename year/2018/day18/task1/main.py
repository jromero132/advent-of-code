# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 18, Task 1.

URL: https://adventofcode.com/2018/day/18
Author: Jose A. Romero
"""

import sys

THREE = 3


def step(grid: list[str]) -> list[str]:
    """Apply one simultaneous acre transition.

    Args:
        grid: Current area rows.

    Returns:
        The area after one minute.
    """
    height, width = len(grid), len(grid[0])
    next_grid = []
    for y in range(height):
        row = []
        for x in range(width):
            neighbors = [
                grid[ny][nx]
                for ny in range(max(0, y - 1), min(height, y + 2))
                for nx in range(max(0, x - 1), min(width, x + 2))
                if (nx, ny) != (x, y)
            ]
            trees, yards = neighbors.count("|"), neighbors.count("#")
            tile = grid[y][x]
            row.append(
                "|"
                if tile == "." and trees >= THREE
                else "#"
                if tile == "|" and yards >= THREE
                else "."
                if tile == "#" and not (yards and trees)
                else tile
            )
        next_grid.append("".join(row))
    return next_grid


def resource_value(grid: list[str]) -> int:
    """Calculate the lumber area's resource value.

    Args:
        grid: Area rows.

    Returns:
        Number of wooded acres times number of lumberyards.
    """
    flat = "".join(grid)
    return flat.count("|") * flat.count("#")


def main() -> None:
    """Main entry point.

    Calculate the resource value after ten minutes.
    """
    grid = sys.stdin.read().splitlines()
    for _ in range(10):
        grid = step(grid)
    print(resource_value(grid))


if __name__ == "__main__":
    main()
