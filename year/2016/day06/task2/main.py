# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 6, Task 2.

URL: https://adventofcode.com/2016/day/6
Author: Jose A. Romero
"""

import sys
from collections import Counter


def main() -> None:
    """Main entry point.

    Determine the least common character in each column of the input grid to reconstruct the
    message.
    """
    grid = list(sys.stdin)
    counter = [Counter(grid[i][j] for i in range(len(grid))) for j in range(len(grid[0]))]
    print("".join(c.most_common()[-1][0] for c in counter))


if __name__ == "__main__":
    main()
