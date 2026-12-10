# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 14, Task 2.

URL: https://adventofcode.com/2015/day/14
Author: Jose A. Romero
"""

import re
import sys

SAMPLE_REINDEER_COUNT = 2


def main() -> None:
    """Main entry point.

    Award one point per second to each leading reindeer and find the winner.
    """
    reindeer = [tuple(map(int, re.findall(r"\d+", line))) for line in sys.stdin.read().splitlines()]
    duration = 1000 if len(reindeer) == SAMPLE_REINDEER_COUNT else 2503
    points = [0] * len(reindeer)
    for second in range(1, duration + 1):
        distances = []
        for speed, fly, rest in reindeer:
            cycle = fly + rest
            complete, remainder = divmod(second, cycle)
            distances.append(complete * speed * fly + speed * min(fly, remainder))
        lead = max(distances)
        for index, traveled in enumerate(distances):
            if traveled == lead:
                points[index] += 1
    print(max(points))


if __name__ == "__main__":
    main()
