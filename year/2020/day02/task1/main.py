# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 2, Task 1.

URL: https://adventofcode.com/2020/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count passwords satisfying the character-frequency policy.
    """
    ans = 0
    for line in sys.stdin:
        line_parts = line.split()
        mi, ma = (int(x) for x in line_parts[0].split("-"))
        ans += mi <= line_parts[2].count(line_parts[1][0]) <= ma

    print(ans)


if __name__ == "__main__":
    main()
