# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 25, Task 1.

URL: https://adventofcode.com/2021/day/25
Author: Jose A. Romero
"""

import sys


def step(east: list[int], south: list[int], width: int) -> tuple[list[int], list[int], bool]:
    """Move both herds simultaneously within each phase using row bitmasks.

    Args:
        east: The east-facing occupancy bits for each row.
        south: The south-facing occupancy bits for each row.
        width: The number of columns, including wraparound.

    Returns:
        The new east and south rows and whether any cucumber moved.
    """
    mask = (1 << width) - 1
    height = len(east)
    empty = [~(e | s) & mask for e, s in zip(east, south, strict=True)]
    destinations = [((row << 1) | (row >> (width - 1))) & free for row, free in zip(east, empty, strict=True)]
    following_east = [
        (row ^ ((dest >> 1) | ((dest & 1) << (width - 1)))) | dest for row, dest in zip(east, destinations, strict=True)
    ]
    moving = [row & ~(following_east[(r + 1) % height] | south[(r + 1) % height]) & mask for r, row in enumerate(south)]
    following_south = [(row ^ moving[r]) | moving[r - 1] for r, row in enumerate(south)]
    return following_east, following_south, any(destinations) or any(moving)


def main() -> None:
    """Main entry point.

    Simulate east-then-south movement until the first step with no movement.
    """
    grid = sys.stdin.read().splitlines()
    east = [sum(1 << c for c, tile in enumerate(row) if tile == ">") for row in grid]
    south = [sum(1 << c for c, tile in enumerate(row) if tile == "v") for row in grid]
    time = 0
    moving = True
    while moving:
        east, south, moving = step(east, south, len(grid[0]))
        time += 1
    print(time)


if __name__ == "__main__":
    main()
