# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 21, Task 1.

URL: https://adventofcode.com/2023/day/21
Author: Jose A. Romero
"""

import sys
from collections import defaultdict

SAMPLE_GRID_SIZE_THRESHOLD = 15


def main() -> None:
    """Main entry point.

    Count garden plots reachable in the requested number of steps.
    """
    sr, sc = 0, 0
    grid = []
    for r, line in enumerate(sys.stdin):
        grid.append(line.strip("\n"))
        for c, ch in enumerate(grid[-1]):
            if ch == "S":
                sr, sc = r, c

    target_steps = 6 if len(grid) < SAMPLE_GRID_SIZE_THRESHOLD else 64
    distance = defaultdict(set, {0: {(sr, sc)}})
    q = [(sr, sc, 0)]
    while q:
        r, c, steps = q.pop(0)
        if steps == target_steps:
            continue

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            rr, cc = r + dr, c + dc
            if (
                0 <= rr < len(grid)
                and 0 <= cc < len(grid[0])
                and grid[rr][cc] != "#"
                and steps + 1 <= target_steps
                and (rr, cc) not in distance[steps + 1]
            ):
                distance[steps + 1].add((rr, cc))
                q.append((rr, cc, steps + 1))

    print(len(distance[target_steps]))


if __name__ == "__main__":
    main()
