# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 25, Task 1.

URL: https://adventofcode.com/2018/day/25
Author: Jose A. Romero
"""

import sys

MAX_DISTANCE = 3


def main() -> None:
    """Main entry point.

    Count connected components under four-dimensional Manhattan distance three.
    """
    points = [tuple(map(int, line.split(","))) for line in sys.stdin if line.strip()]
    parents = list(range(len(points)))

    def find(point: int) -> int:
        while parents[point] != point:
            parents[point] = parents[parents[point]]
            point = parents[point]
        return point

    for index, point in enumerate(points):
        for other_index in range(index):
            other = points[other_index]
            if sum(abs(left - right) for left, right in zip(point, other, strict=True)) <= MAX_DISTANCE:
                root, other_root = find(index), find(other_index)
                parents[root] = other_root
    print(len({find(index) for index in range(len(points))}))


if __name__ == "__main__":
    main()
