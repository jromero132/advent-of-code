# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 2, Task 1.

URL: https://adventofcode.com/2021/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Apply movement instructions and print horizontal position times depth.
    """
    horizontal, depth = 0, 0
    for line in sys.stdin:
        move, steps = line.split()
        steps = int(steps)
        match move:
            case "forward":
                horizontal += steps

            case "down":
                depth += steps

            case "up":
                depth -= steps

            case _:  # Error
                pass

    print(horizontal * depth)


if __name__ == "__main__":
    main()
