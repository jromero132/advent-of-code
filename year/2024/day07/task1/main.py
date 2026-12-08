# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 7, Task 1.

URL: https://adventofcode.com/2024/day/7
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Sum calibration targets achievable by inserting addition or multiplication.
    """
    lines = [line.strip() for line in sys.stdin]
    ans = 0
    for line in lines:
        expected, nums = line.split(": ")
        expected = int(expected)
        nums = [int(num) for num in nums.split()]
        n = len(nums) - 1
        for mask in range(2**n):
            res = nums[0]
            for bit in range(n):
                res = res * nums[bit + 1] if (1 << bit) & mask else res + nums[bit + 1]
                if res > expected and 0 not in nums[bit + 2 :]:
                    break

            if res == expected:
                ans += expected
                break
    print(ans)


if __name__ == "__main__":
    main()
