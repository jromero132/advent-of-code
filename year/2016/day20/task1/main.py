# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 20, Task 1.

URL: https://adventofcode.com/2016/day/20
Author: Jose A. Romero
"""

import sys

PART_TWO = False
SAMPLE_MAXIMUM = 9


def allowed(ranges: list[tuple[int, int]], maximum: int) -> tuple[int, int]:
    """Merge inclusive blocked ranges and return the first gap and gap count."""
    cursor = 0
    available = 0
    first = -1
    for lower, upper in sorted(ranges):
        if lower > maximum:
            break
        clipped_upper = min(upper, maximum)
        if lower > cursor:
            if first < 0:
                first = cursor
            available += lower - cursor
        cursor = max(cursor, clipped_upper + 1)
        if cursor > maximum:
            break
    if cursor <= maximum:
        if first < 0:
            first = cursor
        available += maximum + 1 - cursor
    return first, available


def main() -> None:
    """Main entry point.

    Parse blocked address ranges and print the lowest allowed address.
    """
    ranges = [tuple(map(int, line.split("-"))) for line in sys.stdin if line.strip()]
    maximum = SAMPLE_MAXIMUM if max(upper for _, upper in ranges) <= SAMPLE_MAXIMUM else 4_294_967_295
    result = allowed(ranges, maximum)
    print(result[1] if PART_TWO else result[0])


if __name__ == "__main__":
    main()
