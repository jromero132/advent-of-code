# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 15, Task 1.

URL: https://adventofcode.com/2016/day/15
Author: Jose A. Romero
"""

import re
import sys
from math import gcd, lcm

PART_TWO = False


def solve(discs: list[tuple[int, int]]) -> int:
    """Find the first time all rotating discs align using incremental CRT."""
    timestamp = 0
    step = 1
    for number, (positions, start) in enumerate(discs, 1):
        if (start + timestamp + number) % gcd(step, positions):
            raise ValueError
        while (start + timestamp + number) % positions:
            timestamp += step
        step = lcm(step, positions)
    return timestamp


def main() -> None:
    """Main entry point.

    Parse the disc counts and starting positions, then print the first release time.
    """
    discs = [
        (int(positions), int(start))
        for positions, start in re.findall(r"has (\d+) positions; at time=0, it is at position (\d+)", sys.stdin.read())
    ]
    if PART_TWO:
        discs.append((11, 0))
    print(solve(discs))


if __name__ == "__main__":
    main()
