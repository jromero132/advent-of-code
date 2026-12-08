# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 15, Task 1.

URL: https://adventofcode.com/2023/day/15
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Apply the holiday hash to each initialization step and sum the results.
    """
    sequences = sys.stdin.read().strip().replace("\n", "").split(",")
    ans = 0
    for sequence in sequences:
        h = 0
        for c in sequence:
            h = (h + ord(c)) * 17 % 256

        ans += h

    print(ans)


if __name__ == "__main__":
    main()
