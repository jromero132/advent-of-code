# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 11, Task 2.

URL: https://adventofcode.com/2018/day/11
Author: Jose A. Romero
"""

import sys


def build_table(serial: int) -> list[list[int]]:
    """Build a summed-area table of fuel-cell power.

    Args:
        serial: The grid's serial number.

    Returns:
        A one-cell-padded table of cumulative power sums.
    """
    table = [[0] * 301 for _ in range(301)]
    for y in range(1, 301):
        for x in range(1, 301):
            rack_id = x + 10
            power = (rack_id * (rack_id * y + serial) // 100) % 10 - 5
            table[y][x] = power + table[y - 1][x] + table[y][x - 1] - table[y - 1][x - 1]
    return table


def main() -> None:
    """Main entry point.

    Find the highest-power square of any size.
    """
    table = build_table(int(sys.stdin.read().strip()))
    best_power = -(10**9)
    best = (0, 0, 0)
    for size in range(1, 301):
        limit = 301 - size
        for y in range(limit):
            bottom = y + size
            for x in range(limit):
                right = x + size
                power = table[bottom][right] - table[y][right] - table[bottom][x] + table[y][x]
                if power > best_power:
                    best_power, best = power, (x + 1, y + 1, size)
    print(",".join(map(str, best)))


if __name__ == "__main__":
    main()
