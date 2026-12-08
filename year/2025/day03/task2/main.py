# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 3, Task 2.

URL: https://adventofcode.com/2025/day/3
Author: Jose A. Romero
"""

import sys

N_TURNS = 12


def main() -> None:
    """Main entry point.

    Choose the largest longer joltage from each bank and sum the values.
    """
    ans = 0
    for line in sys.stdin.read().splitlines():
        remaining = line
        digits = []
        for i in range(N_TURNS - 1, -1, -1):
            digits.append(max(remaining[:-i]) if i != 0 else max(remaining))
            remaining = remaining[remaining.index(digits[-1]) + 1 :]

        ans += int("".join(digits))
    print(ans)


if __name__ == "__main__":
    main()
