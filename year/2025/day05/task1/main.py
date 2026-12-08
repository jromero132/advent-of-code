# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 5, Task 1.

URL: https://adventofcode.com/2025/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count ingredient IDs contained in at least one fresh range.
    """
    inp_ranges, ids = sys.stdin.read().split("\n\n")
    inp_ranges = sorted([*map(int, i.split("-"))] for i in inp_ranges.splitlines())
    ids = sorted([*map(int, ids.splitlines())])

    ranges = [inp_ranges[0]]
    for left, right in inp_ranges[1:]:
        if left <= ranges[-1][1]:
            ranges[-1][1] = max(ranges[-1][1], right)

        else:
            ranges.append([left, right])

    ans = 0
    i, p = 0, 0
    while i < len(ids) and p < len(ranges):
        if ids[i] < ranges[p][0]:
            i += 1

        elif ranges[p][0] <= ids[i] <= ranges[p][1]:
            i += 1
            ans += 1

        else:  # ranges[p][1] < ids[i]
            p += 1

    print(ans)


if __name__ == "__main__":
    main()
