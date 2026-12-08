# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 3, Task 1.

URL: https://adventofcode.com/2016/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count the number of valid triangles based on the given side lengths.
    """
    ans = 0
    for line in sys.stdin:
        sides = [int(x) for x in line.split()]
        ans += sum(sides) > 2 * max(sides)
    print(ans)


if __name__ == "__main__":
    main()
