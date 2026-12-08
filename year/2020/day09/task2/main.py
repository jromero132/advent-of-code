# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 9, Task 2.

URL: https://adventofcode.com/2020/day/9
Author: Jose A. Romero
"""

import sys
from collections import defaultdict

MAX_SAMPLE_NUMBERS = 20
MIN_RANGE_SPAN = 2


def main() -> None:
    """Main entry point.

    Find a contiguous range summing to the invalid number and print its weakness.
    """
    nums = [int(x) for x in sys.stdin.read().strip().split("\n")]
    valid = defaultdict(int)
    preamble = 5 if len(nums) <= MAX_SAMPLE_NUMBERS else 25
    for i in range(preamble):
        for j in range(i + 1, preamble):
            valid[nums[i] + nums[j]] += 1

    for i in range(preamble, len(nums)):
        if not valid[nums[i]]:
            target = nums[i]
            break

        for j in range(i - preamble + 1, i):
            valid[nums[i - preamble] + nums[j]] -= 1
            valid[nums[i] + nums[j]] += 1

    left, right, cur = 0, 0, 0
    while True:
        while cur + nums[right] > target:
            if left < right:
                cur -= nums[left]
            else:
                right += 1
            left += 1

        cur += nums[right]
        right += 1
        if cur == target and right - left >= MIN_RANGE_SPAN:
            print(min(nums[left:right]) + max(nums[left:right]))
            break


if __name__ == "__main__":
    main()
