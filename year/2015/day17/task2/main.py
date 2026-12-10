# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 17, Task 2.

URL: https://adventofcode.com/2015/day/17
Author: Jose A. Romero
"""

import sys
from itertools import combinations

SAMPLE_CONTAINER_LIMIT = 6


def main() -> None:
    """Main entry point.

    Count target-volume combinations that use the fewest containers.
    """
    containers = [int(line) for line in sys.stdin if line.strip()]
    target = 25 if len(containers) <= SAMPLE_CONTAINER_LIMIT else 150
    for size in range(len(containers) + 1):
        ways = sum(sum(group) == target for group in combinations(containers, size))
        if ways:
            print(ways)
            return
    print(0)


if __name__ == "__main__":
    main()
