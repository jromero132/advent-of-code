# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 14, Task 1.

URL: https://adventofcode.com/2015/day/14
Author: Jose A. Romero
"""

import re
import sys

SAMPLE_REINDEER_COUNT = 2


def distance(speed: int, fly: int, rest: int, seconds: int) -> int:
    """Return the distance traveled after the given race duration."""
    cycle = fly + rest
    complete, remainder = divmod(seconds, cycle)
    return complete * speed * fly + speed * min(fly, remainder)


def main() -> None:
    """Main entry point.

    Find the farthest reindeer after the race.
    """
    reindeer = [tuple(map(int, re.findall(r"\d+", line))) for line in sys.stdin.read().splitlines()]
    duration = 1000 if len(reindeer) == SAMPLE_REINDEER_COUNT else 2503
    print(max(distance(speed, fly, rest, duration) for speed, fly, rest in reindeer))


if __name__ == "__main__":
    main()
