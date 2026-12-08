# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 6, Task 1.

URL: https://adventofcode.com/2021/day/6
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Simulate lanternfish reproduction for the requested period and print the population.
    """
    nums = sys.stdin.read().strip().split(",")
    state = [0] * 9
    for s in nums:
        state[int(s)] += 1

    for _ in range(80):
        state = [*state[1:], state[0]]
        state[6] += state[-1]

    print(sum(state))


if __name__ == "__main__":
    main()
