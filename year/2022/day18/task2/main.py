# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 18, Task 2.

URL: https://adventofcode.com/2022/day/18
Author: Jose A. Romero
"""

import sys
from collections import deque

Point = tuple[int, int, int]
DIRECTIONS = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


def exterior_surface_area(cubes: set[Point]) -> int:
    """Count cube faces reachable from outside the droplet.

    Flood-fill face-adjacent air within a padded bounding box. Count a face whenever the
    outside air touches lava, leaving enclosed air pockets unvisited.

    Args:
        cubes: The occupied three-dimensional grid positions.

    Returns:
        The exterior surface area, or zero for an empty droplet.
    """
    if not cubes:
        return 0

    lower = tuple(min(point[axis] for point in cubes) - 1 for axis in range(3))
    upper = tuple(max(point[axis] for point in cubes) + 1 for axis in range(3))
    start = lower[0], lower[1], lower[2]
    visited = {start}
    queue = deque([start])
    area = 0
    while queue:
        x, y, z = queue.popleft()
        for dx, dy, dz in DIRECTIONS:
            neighbor = x + dx, y + dy, z + dz
            if neighbor in cubes:
                area += 1

            elif neighbor not in visited and all(lower[axis] <= neighbor[axis] <= upper[axis] for axis in range(3)):
                visited.add(neighbor)
                queue.append(neighbor)

    return area


def main() -> None:
    """Main entry point.

    Read the lava droplet's cube coordinates and print its exterior surface area.
    """
    cubes = set()
    for line in sys.stdin:
        if line.strip():
            x, y, z = map(int, line.split(","))
            cubes.add((x, y, z))

    print(exterior_surface_area(cubes))


if __name__ == "__main__":
    main()
