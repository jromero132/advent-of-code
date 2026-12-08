# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 8, Task 1.

URL: https://adventofcode.com/2021/day/8
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count output digits with uniquely identifiable segment counts.
    """
    ans = 0
    for info in sys.stdin:
        _, output = info.strip().split(" | ")
        for signal in output.split():
            if len(signal) in (2, 3, 4, 7):  # check if the signal is a 1, 7, 4 or 8 respectively
                ans += 1

    print(ans)


if __name__ == "__main__":
    main()
