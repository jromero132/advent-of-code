# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 1, Task 1.

URL: https://adventofcode.com/2020/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Find two expense entries that sum to the target and print their product.
    """
    checked = set()
    for n in (int(line) for line in sys.stdin):
        if 2020 - n in checked:
            print(n * (2020 - n))
            break
        checked.add(n)


if __name__ == "__main__":
    main()
