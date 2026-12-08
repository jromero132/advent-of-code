# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 10, Task 1.

URL: https://adventofcode.com/2020/day/10
Author: Jose A. Romero
"""

import itertools
import sys

MAX_JOLTAGE_GAP = 3


def main() -> None:
    """Main entry point.

    Count adapter joltage gaps and print the product of the required gap counts.
    """
    adapters = [0, *sorted(int(x) for x in sys.stdin.read().strip().split("\n"))]
    jolt1, jolt3 = 0, 0
    for a1, a2 in itertools.pairwise(adapters):
        jolt1 += a2 - a1 == 1
        jolt3 += a2 - a1 == MAX_JOLTAGE_GAP

    print(jolt1 * (jolt3 + 1))


if __name__ == "__main__":
    main()
