# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 19, Task 1.

URL: https://adventofcode.com/2024/day/19
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count towel designs that can be assembled from the available patterns.
    """
    patterns, designs = sys.stdin.read().split("\n\n")
    patterns = {*patterns.strip().split(", ")}
    designs = designs.strip().split("\n")

    ans = 0
    for design in designs:
        dp = [False] * (len(design) + 1)
        dp[len(design)] = True
        for i in range(len(design) - 1, -1, -1):
            for pattern in patterns:
                dp[i] |= pattern == design[i : i + len(pattern)] and dp[i + len(pattern)]

        ans += dp[0]
    print(ans)


if __name__ == "__main__":
    main()
