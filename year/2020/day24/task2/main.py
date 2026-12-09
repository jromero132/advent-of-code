# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 24, Task 2.

URL: https://adventofcode.com/2020/day/24
Author: Jose A. Romero
"""

import sys
from collections import Counter

STEPS = {"e": (1, 0), "se": (0, 1), "sw": (-1, 1), "w": (-1, 0), "nw": (0, -1), "ne": (1, -1)}
BIRTH_NEIGHBORS = 2
Point = tuple[int, int]


def flip_tiles(text: str) -> set[Point]:
    """Toggle the destination of every path on an axial-coordinate hex grid.

    Args:
        text: One direction sequence per line.

    Returns:
        The coordinates of the black tiles.
    """
    black = set()
    for line in text.splitlines():
        if not line:
            continue

        x = y = index = 0
        while index < len(line):
            length = 2 if line[index] in "ns" else 1
            dx, dy = STEPS[line[index : index + length]]
            x += dx
            y += dy
            index += length

        black.symmetric_difference_update({(x, y)})

    return black


def evolve(black: set[Point], days: int) -> set[Point]:
    """Apply daily hexagonal neighbor-count rules using only the active frontier.

    Args:
        black: The initial black tile coordinates.
        days: The number of simultaneous updates.

    Returns:
        The final black tile coordinates.
    """
    for _ in range(days):
        counts = Counter((x + dx, y + dy) for x, y in black for dx, dy in STEPS.values())
        black = {
            point for point, count in counts.items() if count == BIRTH_NEIGHBORS or (count == 1 and point in black)
        }
    return black


def main() -> None:
    """Main entry point.

    Start from the same flipped tiles and apply one hundred daily neighbor updates.
    """
    print(len(evolve(flip_tiles(sys.stdin.read()), 100)))


if __name__ == "__main__":
    main()
