# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 9, Task 1.

URL: https://adventofcode.com/2020/day/9
Author: Jose A. Romero
"""

import sys
from collections import defaultdict

MAX_SAMPLE_NUMBERS = 20


def main() -> None:
    """Main entry point.

    Find the first number that is not the sum of two values in its preamble.
    """
    nums = [int(x) for x in sys.stdin.read().strip().split("\n")]
    valid = defaultdict(int)
    preamble = 5 if len(nums) <= MAX_SAMPLE_NUMBERS else 25
    for i in range(preamble):
        for j in range(i + 1, preamble):
            valid[nums[i] + nums[j]] += 1

    for i in range(preamble, len(nums)):
        if not valid[nums[i]]:
            print(nums[i])
            break

        for j in range(i - preamble + 1, i):
            valid[nums[i - preamble] + nums[j]] -= 1
            valid[nums[i] + nums[j]] += 1


if __name__ == "__main__":
    main()
