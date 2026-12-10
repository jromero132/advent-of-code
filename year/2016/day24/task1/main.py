# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 24, Task 1.

URL: https://adventofcode.com/2016/day/24
Author: Jose A. Romero
"""

import sys
from collections import deque
from itertools import pairwise, permutations

PART_TWO = False


def pairwise_distances(
    locations: dict[int, tuple[int, int]], open_cells: set[tuple[int, int]]
) -> dict[tuple[int, int], int]:
    """Compute shortest paths between every numbered location."""
    distances: dict[tuple[int, int], int] = {}
    for label, start in locations.items():
        queue = deque([(start, 0)])
        visited = {start}
        while queue:
            position, distance = queue.popleft()
            for other, destination in locations.items():
                if position == destination:
                    distances[label, other] = distance
            for x, y in (
                (position[0] - 1, position[1]),
                (position[0] + 1, position[1]),
                (position[0], position[1] - 1),
                (position[0], position[1] + 1),
            ):
                if (x, y) in open_cells and (x, y) not in visited:
                    visited.add((x, y))
                    queue.append(((x, y), distance + 1))
    return distances


def shortest_route(lines: list[str], *, return_to_start: bool = False) -> int:
    """Find the shortest route visiting all numbered points on the grid."""
    locations: dict[int, tuple[int, int]] = {}
    open_cells = set()
    for y, line in enumerate(lines):
        for x, character in enumerate(line):
            if character != "#":
                open_cells.add((x, y))
            if character.isdigit():
                locations[int(character)] = (x, y)
    labels = sorted(locations)
    distances = pairwise_distances(locations, open_cells)
    others = [label for label in labels if label != 0]
    best = 1 << 60
    for route in permutations(others):
        chain = (0, *route)
        distance = sum(distances[first, second] for first, second in pairwise(chain))
        if return_to_start:
            distance += distances[route[-1], 0]
        best = min(best, distance)
    return best


def main() -> None:
    """Main entry point.

    Read the duct map and print the shortest complete route starting at zero.
    """
    print(shortest_route(sys.stdin.read().splitlines(), return_to_start=PART_TWO))


if __name__ == "__main__":
    main()
