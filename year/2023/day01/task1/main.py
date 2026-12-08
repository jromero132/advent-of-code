# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 1, Task 1.

URL: https://adventofcode.com/2023/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Extract each line's first and last numeric digits and sum calibration values.
    """
    ans = 0
    for line in sys.stdin:
        first, last = None, None
        for c in line:
            if c.isdigit():
                first = c if first is None else first
                last = c

        ans += int(first + last)

    print(ans)


if __name__ == "__main__":
    main()
