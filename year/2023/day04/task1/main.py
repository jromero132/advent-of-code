# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 4, Task 1.

URL: https://adventofcode.com/2023/day/4
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Score scratchcards by their matching numbers and sum the points.
    """
    ans = 0
    for line in sys.stdin:
        _, card = line.split(":")
        winning_nums, nums = (set(part.strip().split()) for part in card.split("|"))
        n = len(nums.intersection(winning_nums))
        ans += 0 if n == 0 else 2 ** (n - 1)

    print(ans)


if __name__ == "__main__":
    main()
