# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 1, Task 2.

URL: https://adventofcode.com/2024/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Weight each left-hand location by its frequency in the right-hand list.
    """
    group1, group2 = [], []
    for line in sys.stdin:
        n1, n2 = (int(x) for x in line.split())
        group1.append(n1)
        group2.append(n2)

    print(sum(x * group2.count(x) for x in group1))


if __name__ == "__main__":
    main()
