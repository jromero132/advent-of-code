# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 5, Task 2.

URL: https://adventofcode.com/2017/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of integers from standard input, representing a jump offset list, and prints
    the number of steps required to exit the list by following the modified jump instructions.
    """
    min_offset = 3

    grid = [int(x) for x in sys.stdin]
    idx, steps = 0, 0
    while 0 <= idx < len(grid):
        tmp = grid[idx]

        if grid[idx] >= min_offset:
            grid[idx] -= 1

        else:
            grid[idx] += 1

        idx += tmp
        steps += 1

    print(steps)


if __name__ == "__main__":
    main()
