# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 6, Task 1.

URL: https://adventofcode.com/2015/day/6
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the number of lights that are on after following the instructions.
    This can be done with a 2D Fenwick tree or segment tree, but not worth it tbh :)
    """
    n = 1000
    grid = [[False] * n for _ in range(n)]
    function = [
        (
            "turn on",
            lambda _: 1,
        ),
        (
            "turn off",
            lambda _: 0,
        ),
        (
            "toggle",
            lambda x: 1 - x,
        ),
    ]
    for line in sys.stdin:
        line_parts = line.split()
        x1, y1 = (int(n) for n in line_parts[-3].split(","))
        x2, y2 = (int(n) for n in line_parts[-1].split(","))
        func = next(function[i][1] for i in range(len(function)) if line.startswith(function[i][0]))
        for i in range(x1, x2 + 1):
            for j in range(y1, y2 + 1):
                grid[i][j] = func(grid[i][j])

    print(sum(x for row in grid for x in row))


if __name__ == "__main__":
    main()
