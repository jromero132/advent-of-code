# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 2, Task 1.

URL: https://adventofcode.com/2024/day/2
Author: Jose A. Romero
"""

import sys

MAX_LEVEL_DIFFERENCE = 3


def main() -> None:
    """Main entry point.

    Count reports with monotonic levels and permitted adjacent differences.
    """
    ans = 0
    for line in sys.stdin:
        nums = [int(x) for x in line.split()]
        ans += all(1 <= nums[i] - nums[i - 1] <= MAX_LEVEL_DIFFERENCE for i in range(1, len(nums))) or all(
            -MAX_LEVEL_DIFFERENCE <= nums[i] - nums[i - 1] <= -1 for i in range(1, len(nums))
        )

    print(ans)


if __name__ == "__main__":
    main()
