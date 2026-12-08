# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 6, Task 1.

URL: https://adventofcode.com/2025/day/6
Author: Jose A. Romero
"""

import sys
from math import prod


def main() -> None:
    """Main entry point.

    Parse the arithmetic worksheet and sum the column calculation results.
    """
    array = [line.split() for line in sys.stdin.read().splitlines()]
    ans = 0
    for problem in map(list, zip(*array, strict=False)):
        ans += sum(map(int, problem)) if problem.pop() == "+" else prod(map(int, problem))

    print(ans)


if __name__ == "__main__":
    main()
