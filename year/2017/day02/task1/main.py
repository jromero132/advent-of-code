# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 2, Task 1.

URL: https://adventofcode.com/2017/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of lines from standard input, each containing space-separated integers, and
    prints the sum of the differences between the maximum and minimum values in each line.
    """
    ans = 0
    for line in sys.stdin:
        nums = [int(n) for n in line.split()]
        ans += max(nums) - min(nums)

    print(ans)


if __name__ == "__main__":
    main()
