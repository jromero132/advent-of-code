# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 5, Task 2.

URL: https://adventofcode.com/2025/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Merge the fresh ranges and count all IDs they cover.
    """
    inp_ranges, _ = sys.stdin.read().split("\n\n")
    inp_ranges = sorted([*map(int, i.split("-"))] for i in inp_ranges.splitlines())

    ranges = [inp_ranges[0]]
    for left, right in inp_ranges[1:]:
        if left <= ranges[-1][1]:
            ranges[-1][1] = max(ranges[-1][1], right)

        else:
            ranges.append([left, right])

    print(sum(right - left + 1 for left, right in ranges))


if __name__ == "__main__":
    main()
