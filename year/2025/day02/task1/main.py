# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 2, Task 1.

URL: https://adventofcode.com/2025/day/2
Author: Jose A. Romero
"""

import sys
from bisect import bisect_left
from itertools import accumulate


def main() -> None:
    """Main entry point.

    Sum IDs whose decimal representation consists of two identical halves.
    """
    invalid_ids = [int(str(i) * 2) for i in range(1, 10**6)]
    pref_sum = [0, *accumulate(invalid_ids)]

    pairs = sys.stdin.read().strip().split(",")
    ans = 0
    for pair in pairs:
        left, right = map(int, pair.split("-"))
        pos_l = bisect_left(invalid_ids, left)
        pos_r = bisect_left(invalid_ids, right + 1)
        ans += pref_sum[pos_r] - pref_sum[pos_l]
    print(ans)


if __name__ == "__main__":
    main()
