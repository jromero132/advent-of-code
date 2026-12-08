# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 1, Task 2.

URL: https://adventofcode.com/2022/day/1
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Print the combined calorie total of the three largest inventories.
    """
    data = [0]
    for line in sys.stdin:
        if line == "\n":
            data.append(0)

        else:
            data[-1] += int(line)

    print(sum(sorted(data)[-3:]))


if __name__ == "__main__":
    main()
