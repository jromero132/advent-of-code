# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 18, Task 2.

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
    result = []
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
        result.append("".join(row))
    return result


def main() -> None:
    """Main entry point.

    Calculate the resource value after one billion minutes using cycle detection.
    """
    grid = sys.stdin.read().splitlines()
    target = 1_000_000_000
    seen = {}
    minute = 0
    while minute < target:
        key = tuple(grid)
        if key in seen:
            cycle = minute - seen[key]
            minute += (target - minute) // cycle * cycle
            if minute == target:
                break
        else:
            seen[key] = minute
        grid = step(grid)
        minute += 1
    flat = "".join(grid)
    print(flat.count("|") * flat.count("#"))


if __name__ == "__main__":
    main()
