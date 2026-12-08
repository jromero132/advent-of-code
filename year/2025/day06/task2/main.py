# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 6, Task 2.

URL: https://adventofcode.com/2025/day/6
Author: Jose A. Romero
"""

import sys
from math import prod


def main() -> None:
    """Main entry point.

    Read the worksheet's vertical digit groups and sum their calculation results.
    """
    array = [line + " " for line in sys.stdin.read().splitlines()]
    ans = 0
    op, nums = None, []
    for i in range(len(array[0])):
        if all(txt[i] == " " for txt in array):
            if nums:
                ans += sum(nums) if op == "+" else prod(nums)
            op, nums = None, []
            continue

        if op is None and array[-1][i] != " ":
            op = array[-1][i]

        nums.append(int("".join(txt[i] for txt in array[:-1])))

    print(ans)


if __name__ == "__main__":
    main()
