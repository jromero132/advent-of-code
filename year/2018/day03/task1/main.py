# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 3, Task 1.

URL: https://adventofcode.com/2018/day/3
Author: Jose A. Romero
"""

import itertools
import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of rectangle descriptions from standard input and prints the number of grid
    cells that are covered by more than one rectangle.
    """
    target_num_of_overlaps = 2

    max_x, max_y = 0, 0
    rectangles = []
    for line in sys.stdin:
        desc = line.split()
        x, y = (int(n) for n in desc[2].strip(":").split(","))
        len_x, len_y = (int(n) for n in desc[3].split("x"))
        rectangles.append(((x, y), (x + len_x, y + len_y)))
        max_x = max(max_x, x + len_x)
        max_y = max(max_y, y + len_y)

    grid = [[0] * max_y for _ in range(max_x)]
    ans = 0
    for rectangle in rectangles:
        for i, j in itertools.product(range(rectangle[0][0], rectangle[1][0]), range(rectangle[0][1], rectangle[1][1])):
            grid[i][j] += 1
            ans += grid[i][j] == target_num_of_overlaps

    print(ans)


if __name__ == "__main__":
    main()
