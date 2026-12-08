# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 1, Task 1.

URL: https://adventofcode.com/2019/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Read module masses and print their total fuel requirement.
    """
    print(sum(int(module) // 3 - 2 for module in sys.stdin))


if __name__ == "__main__":
    main()
