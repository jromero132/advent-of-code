# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 1, Task 1.

URL: https://adventofcode.com/2015/day/1
Author: Jose A. Romero
"""


def main() -> None:
    """Main entry point.

    Compute the final floor based on the input string.
    """
    line = input()
    print(sum(1 if c == "(" else -1 for c in line))


if __name__ == "__main__":
    main()
