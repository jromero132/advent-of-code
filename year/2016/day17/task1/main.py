# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 17, Task 1.

URL: https://adventofcode.com/2016/day/17
Author: Jose A. Romero
"""

import hashlib
import sys
from collections import deque

PART_TWO = False
GRID_SIZE = 4


def paths(passcode: str) -> tuple[str, int]:
    """Return the shortest path and longest path length through the vault."""
    queue = deque([(0, 0, "")])
    shortest = ""
    longest = 0
    directions = ((0, -1, "U"), (0, 1, "D"), (-1, 0, "L"), (1, 0, "R"))
    while queue:
        x, y, path = queue.popleft()
        if (x, y) == (3, 3):
            if not shortest:
                shortest = path
            longest = max(longest, len(path))
            continue
        doors = hashlib.md5(f"{passcode}{path}".encode()).hexdigest()[:4]
        for door, (dx, dy, letter) in zip(doors, directions, strict=True):
            nx, ny = x + dx, y + dy
            if door in "bcdef" and 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
                queue.append((nx, ny, path + letter))
    return shortest, longest


def main() -> None:
    """Main entry point.

    Read the vault passcode and print the shortest sequence of moves to the vault.
    """
    result = paths(sys.stdin.read().strip())
    print(result[1] if PART_TWO else result[0])


if __name__ == "__main__":
    main()
