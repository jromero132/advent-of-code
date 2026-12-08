# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 14, Task 1.

URL: https://adventofcode.com/2024/day/14
Author: Jose A. Romero
"""

import itertools
import math
import sys

MAX_SAMPLE_ROBOTS = 15


def main() -> None:
    """Main entry point.

    Advance robots on the wrapping grid and multiply the quadrant populations.
    """
    robots = [[[int(x) for x in s[2:].split(",")] for s in line.strip().split(" ")] for line in sys.stdin]
    size = [11, 7] if len(robots) <= MAX_SAMPLE_ROBOTS else [101, 103]
    for _, (p, v) in itertools.product(range(100), robots):
        for i in range(len(size)):
            p[i] += v[i]
            if p[i] < 0 or p[i] >= size[i]:
                p[i] %= size[i]

    for i in range(len(size)):
        size[i] //= 2

    quadrants = [0] * 4
    for p, _ in robots:
        q, valid = 0, True
        for i in range(len(size)):
            valid &= p[i] != size[i]  # Middle horizontal and vertical lines
            q |= (p[i] > size[i]) << i

        if valid:
            quadrants[q] += 1

    print(math.prod(quadrants))


if __name__ == "__main__":
    main()
