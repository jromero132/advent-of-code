# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 1, Task 1.

URL: https://adventofcode.com/2021/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count increases between consecutive depth measurements.
    """
    ans = 0
    prev = int(sys.stdin.readline())
    for cur in (int(x) for x in sys.stdin):
        ans += prev < cur
        prev = cur

    print(ans)


if __name__ == "__main__":
    main()
