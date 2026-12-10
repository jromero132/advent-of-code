# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 17, Task 1.

URL: https://adventofcode.com/2015/day/17
Author: Jose A. Romero
"""

import sys
from itertools import combinations

SAMPLE_CONTAINER_LIMIT = 6


def target_for(containers: list[int]) -> int:
    """Select the sample or puzzle target from the container capacities."""
    return 25 if len(containers) <= SAMPLE_CONTAINER_LIMIT else 150


def main() -> None:
    """Main entry point.

    Count the ways to store the target volume using the available containers.
    """
    containers = [int(line) for line in sys.stdin if line.strip()]
    target = target_for(containers)
    print(sum(sum(group) == target for size in range(len(containers) + 1) for group in combinations(containers, size)))


if __name__ == "__main__":
    main()
