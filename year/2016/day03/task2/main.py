# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 3, Task 2.

URL: https://adventofcode.com/2016/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count the number of valid triangles based on the given side lengths, considering columns of
    three lines at a time.
    """
    triangles = []
    for i, line in enumerate(sys.stdin):
        if i % 3 == 0:
            triangles.extend(([], [], []))

        for j, side in enumerate(int(x) for x in line.split()):
            triangles[-3 + j].append(side)

    print(sum(sum(triangle) > 2 * max(triangle) for triangle in triangles))


if __name__ == "__main__":
    main()
