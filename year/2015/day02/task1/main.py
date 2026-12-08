# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 2, Task 1.

URL: https://adventofcode.com/2015/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the total wrapping paper needed for all presents.
    """
    ans = 0
    for line in sys.stdin:
        dims = [int(n) for n in line.split("x")]
        faces = [dims[i] * dims[j] for i in range(len(dims)) for j in range(i + 1, len(dims))]
        ans += 2 * sum(faces) + min(faces)

    print(ans)


if __name__ == "__main__":
    main()
