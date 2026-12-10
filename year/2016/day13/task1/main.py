# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 13, Task 1.

URL: https://adventofcode.com/2016/day/13
Author: Jose A. Romero
"""

import sys
from collections import deque

PART_TWO = False
SAMPLE_FAVORITE = 10


def shortest_path(favorite: int, target: tuple[int, int]) -> int:
    """Return the shortest distance through open, non-negative coordinates."""
    queue = deque([((1, 1), 0)])
    visited = {(1, 1)}
    while queue:
        (x, y), steps = queue.popleft()
        if (x, y) == target:
            return steps
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if nx < 0 or ny < 0 or (nx, ny) in visited:
                continue
            value = nx * nx + 3 * nx + 2 * nx * ny + ny + ny * ny + favorite
            if value.bit_count() % 2 == 0:
                visited.add((nx, ny))
                queue.append(((nx, ny), steps + 1))
    raise ValueError


def reachable_count(favorite: int, limit: int) -> int:
    """Count distinct open locations reachable within the move limit."""
    queue = deque([((1, 1), 0)])
    visited = {(1, 1)}
    while queue:
        (x, y), steps = queue.popleft()
        if steps == limit:
            continue
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if nx < 0 or ny < 0 or (nx, ny) in visited:
                continue
            value = nx * nx + 3 * nx + 2 * nx * ny + ny + ny * ny + favorite
            if value.bit_count() % 2 == 0:
                visited.add((nx, ny))
                queue.append(((nx, ny), steps + 1))
    return len(visited)


def main() -> None:
    """Main entry point.

    Read the designer's favorite number and print the shortest route to the target.
    """
    favorite = int(sys.stdin.read().strip())
    if PART_TWO:
        print(reachable_count(favorite, 50))
        return
    target = (7, 4) if favorite == SAMPLE_FAVORITE else (31, 39)
    print(shortest_path(favorite, target))


if __name__ == "__main__":
    main()
