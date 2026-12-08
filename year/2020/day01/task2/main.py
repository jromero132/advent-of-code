# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 1, Task 2.

URL: https://adventofcode.com/2020/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Find three expense entries that sum to the target and print their product.
    """
    entries = [int(line) for line in sys.stdin]
    for i, n in enumerate(entries):
        checked = set()
        for m in entries[i + 1 :]:
            if 2020 - n - m in checked:
                print(n * m * (2020 - n - m))
                return
            checked.add(m)


if __name__ == "__main__":
    main()
