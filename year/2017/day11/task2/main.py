# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 11, Task 2.

URL: https://adventofcode.com/2017/day/11
Author: Jose A. Romero
"""

import sys

MOVES = {
    "n": (0, -1),
    "ne": (1, -1),
    "se": (1, 0),
    "s": (0, 1),
    "sw": (-1, 1),
    "nw": (-1, 0),
}


def distance(x: int, y: int) -> int:
    """Return the shortest hex-grid distance from the origin to an axial coordinate."""
    return max(abs(x), abs(y), abs(x + y))


def main() -> None:
    """Main entry point.

    Follow the supplied hex-grid path and print the greatest distance reached along the way.
    """
    x = y = farthest = 0
    for move in sys.stdin.read().strip().split(","):
        if move:
            dx, dy = MOVES[move]
            x += dx
            y += dy
            farthest = max(farthest, distance(x, y))
    print(farthest)


if __name__ == "__main__":
    main()
