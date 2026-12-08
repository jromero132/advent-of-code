# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 2, Task 2.

URL: https://adventofcode.com/2015/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the total ribbon length needed for all presents.
    """
    ans = 0
    for line in sys.stdin:
        dims = [int(n) for n in line.split("x")]
        ribbon, bow, m = 0, 1, 0
        for d in dims:
            m = max(m, d)
            ribbon += d
            bow *= d

        ans += 2 * (ribbon - m) + bow
    print(ans)


if __name__ == "__main__":
    main()
