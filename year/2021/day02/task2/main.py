# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 2, Task 2.

URL: https://adventofcode.com/2021/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Track submarine aim while applying movement instructions and print the result.
    """
    horizontal, depth, aim = 0, 0, 0
    for line in sys.stdin:
        move, steps = line.split()
        steps = int(steps)
        match move:
            case "forward":
                horizontal += steps
                depth += aim * steps

            case "down":
                aim += steps

            case "up":
                aim -= steps

            case _:  # Error
                pass

    print(horizontal * depth)


if __name__ == "__main__":
    main()
