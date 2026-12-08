# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 6, Task 2.

URL: https://adventofcode.com/2022/day/6
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Find the first start-of-message marker in the signal.
    """
    line = sys.stdin.read().strip()
    marker_size = 14
    print(
        next(
            (str(i) for i in range(marker_size, len(line) + 1) if len(set(line[i - marker_size : i])) == marker_size),
            "-1",
        ),
    )


if __name__ == "__main__":
    main()
