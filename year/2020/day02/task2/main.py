# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 2, Task 2.

URL: https://adventofcode.com/2020/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Count passwords with the required character at exactly one policy position.
    """
    ans = 0
    for line in sys.stdin:
        line_parts = line.split()
        i, j = (int(x) - 1 for x in line_parts[0].split("-"))
        ans += (line_parts[2][i] == line_parts[1][0]) != (line_parts[2][j] == line_parts[1][0])

    print(ans)


if __name__ == "__main__":
    main()
