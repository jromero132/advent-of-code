# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 1, Task 1.

URL: https://adventofcode.com/2018/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of integers from standard input, representing frequency changes, and prints
    the resulting frequency after applying all changes.
    """
    print(sum(int(line.strip()) for line in sys.stdin))


if __name__ == "__main__":
    main()
