# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 9, Task 2.

URL: https://adventofcode.com/2023/day/9
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Extrapolate the previous value of each history and sum the results.
    """
    ans = 0
    for line in sys.stdin:
        arrays = [[int(x) for x in line.strip().split()]]
        while any(x != 0 for x in arrays[-1]):
            arrays.append([b - a for a, b in zip(arrays[-1], arrays[-1][1:], strict=False)])

        a = 0
        for i in range(len(arrays) - 1, -1, -1):
            a = arrays[i][0] - a

        ans += a
    print(ans)


if __name__ == "__main__":
    main()
