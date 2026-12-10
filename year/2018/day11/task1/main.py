# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 11, Task 1.

URL: https://adventofcode.com/2018/day/11
Author: Jose A. Romero
"""

import sys


def build_grid(serial: int) -> list[list[int]]:
    """Build the 300-by-300 fuel-cell power grid.

    Args:
        serial: The grid's serial number.

    Returns:
        Power levels indexed by zero-based row and column.
    """
    grid = []
    for y in range(1, 301):
        row = []
        for x in range(1, 301):
            rack_id = x + 10
            row.append((rack_id * (rack_id * y + serial) // 100) % 10 - 5)
        grid.append(row)
    return grid


def build_summed_area(grid: list[list[int]]) -> list[list[int]]:
    """Build a summed-area table for constant-time square queries.

    Args:
        grid: Power levels indexed by zero-based row and column.

    Returns:
        A one-cell-padded table of cumulative power sums.
    """
    table = [[0] * 301 for _ in range(301)]
    for y, row in enumerate(grid, 1):
        for x, power in enumerate(row, 1):
            table[y][x] = power + table[y - 1][x] + table[y][x - 1] - table[y - 1][x - 1]
    return table


def main() -> None:
    """Main entry point.

    Find the 3-by-3 square with the largest total power.
    """
    serial = int(sys.stdin.read().strip())
    table = build_summed_area(build_grid(serial))
    best_power = -(10**9)
    best = (0, 0)
    for y in range(298):
        for x in range(298):
            right, bottom = x + 3, y + 3
            power = table[bottom][right] - table[y][right] - table[bottom][x] + table[y][x]
            if power > best_power:
                best_power, best = power, (x + 1, y + 1)
    print(f"{best[0]},{best[1]}")


if __name__ == "__main__":
    main()
