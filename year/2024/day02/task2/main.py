# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 2, Task 2.

URL: https://adventofcode.com/2024/day/2
Author: Jose A. Romero
"""

import sys

MAX_LEVEL_DIFFERENCE = 3


def is_safe_report(nums: list[int]) -> bool:
    """Check if a list of numbers represents a safe report.

    A report is considered safe if the differences between consecutive numbers are either all
    between 1 and 3 (inclusive) in ascending order, or all between -3 and -1 (inclusive) in
    descending order.

    Args:
        nums (list[int]): A list of integers to check.

    Returns:
        bool: True if the report is safe, False otherwise.

    """
    return all(1 <= nums[i] - nums[i - 1] <= MAX_LEVEL_DIFFERENCE for i in range(1, len(nums))) or all(
        -MAX_LEVEL_DIFFERENCE <= nums[i] - nums[i - 1] <= -1 for i in range(1, len(nums))
    )


def main() -> None:
    """Main entry point.

    Count reports that become safe after removing at most one level.
    """
    ans = 0
    for line in sys.stdin:
        nums = [int(x) for x in line.split()]
        for i in range(len(nums) + 1):
            if is_safe_report(nums[:i] + nums[i + 1 :]):
                ans += 1
                break

    print(ans)


if __name__ == "__main__":
    main()
