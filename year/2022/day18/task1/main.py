# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 18, Task 1.

URL: https://adventofcode.com/2022/day/18
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int, int]
DIRECTIONS = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


def surface_area(cubes: set[Point]) -> int:
    """Count the exposed faces of a collection of unit cubes.

    Check the six face-adjacent positions of each cube, including faces bordering enclosed air.

    Args:
        cubes: The occupied three-dimensional grid positions.

    Returns:
        The total number of faces not shared with another cube.
    """
    return sum((x + dx, y + dy, z + dz) not in cubes for x, y, z in cubes for dx, dy, dz in DIRECTIONS)


def main() -> None:
    """Main entry point.

    Read the lava droplet's cube coordinates and print its total surface area.
    """
    cubes = set()
    for line in sys.stdin:
        if line.strip():
            x, y, z = map(int, line.split(","))
            cubes.add((x, y, z))

    print(surface_area(cubes))


if __name__ == "__main__":
    main()
