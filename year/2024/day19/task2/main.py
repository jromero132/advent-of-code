# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 19, Task 2.

URL: https://adventofcode.com/2024/day/19
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count all pattern arrangements that assemble the requested towel designs.
    """
    patterns, designs = sys.stdin.read().split("\n\n")
    patterns = {*patterns.strip().split(", ")}
    designs = designs.strip().split("\n")

    ans = 0
    for design in designs:
        dp = [0] * (len(design) + 1)
        dp[len(design)] = 1
        for i in range(len(design) - 1, -1, -1):
            for pattern in patterns:
                dp[i] += dp[i + len(pattern)] if pattern == design[i : i + len(pattern)] else 0

        ans += dp[0]
    print(ans)


if __name__ == "__main__":
    main()
