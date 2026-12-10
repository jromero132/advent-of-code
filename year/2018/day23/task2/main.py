# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 23, Task 2.

URL: https://adventofcode.com/2018/day/23
Author: Jose A. Romero
"""

import heapq
import re
import sys


def main() -> None:
    """Main entry point.

    Find the closest-to-origin point covered by the most nanobots.
    """
    bots = [tuple(map(int, re.findall(r"-?\d+", line))) for line in sys.stdin]
    minimum = [min(bot[axis] - bot[3] for bot in bots) for axis in range(3)]
    maximum = [max(bot[axis] + bot[3] for bot in bots) for axis in range(3)]
    size = 1
    while size < max(maximum[axis] - minimum[axis] + 1 for axis in range(3)):
        size *= 2
    initial = tuple(minimum)

    def distance_to_cube(point: tuple[int, int, int], origin: tuple[int, int, int], width: int) -> int:
        """Return the Manhattan distance from a point to a cube.

        Args:
            point: Coordinate to measure.
            origin: Minimum corner of the cube.
            width: Cube edge length.

        Returns:
            Minimum Manhattan distance to any cube coordinate.
        """
        return sum(max(origin[axis] - point[axis], 0, point[axis] - (origin[axis] + width - 1)) for axis in range(3))

    def overlap(origin: tuple[int, int, int], width: int) -> int:
        return sum(distance_to_cube(bot[:3], origin, width) <= bot[3] for bot in bots)

    queue = [(-overlap(initial, size), distance_to_cube((0, 0, 0), initial, size), size, *initial)]
    while queue:
        _, distance, width, x, y, z = heapq.heappop(queue)
        if width == 1:
            print(distance)
            return
        half = width // 2
        for dx in (0, half):
            for dy in (0, half):
                for dz in (0, half):
                    origin = (x + dx, y + dy, z + dz)
                    heapq.heappush(
                        queue,
                        (
                            -overlap(origin, half),
                            distance_to_cube((0, 0, 0), origin, half),
                            half,
                            *origin,
                        ),
                    )


if __name__ == "__main__":
    main()
