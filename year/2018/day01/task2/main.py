# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 1, Task 2.

URL: https://adventofcode.com/2018/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of integers from standard input, representing frequency changes, and prints
    the first frequency that is reached twice.
    """
    data = [int(line.strip()) for line in sys.stdin]
    i, cur, seen = 0, 0, set()
    while cur not in seen:
        seen.add(cur)
        cur += data[i]
        i = 0 if i + 1 == len(data) else i + 1

    print(cur)


if __name__ == "__main__":
    main()
