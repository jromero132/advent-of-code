# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 7, Task 2.

URL: https://adventofcode.com/2024/day/7
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Include concatenation when testing which calibration targets are achievable.
    """
    lines = [line.strip() for line in sys.stdin]
    ans = 0
    for line in lines:
        expected, nums = line.split(": ")
        expected = int(expected)
        nums = [int(num) for num in nums.split()]
        values = {nums[0]}
        for i, num in enumerate(nums[1:], start=1):
            values = {
                result
                for value in values
                for result in (value + num, value * num, int(str(value) + str(num)))
                if result <= expected or 0 in nums[i + 1 :]
            }
        if expected in values:
            ans += expected
    print(ans)


if __name__ == "__main__":
    main()
