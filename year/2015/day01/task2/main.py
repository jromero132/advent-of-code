# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 1, Task 2.

URL: https://adventofcode.com/2015/day/1
Author: Jose A. Romero
"""


def main() -> None:
    """Main entry point.

    Compute the position of the first character that causes the floor to reach -1.
    """
    line = input()
    floor = 0
    for i, c in enumerate(line, start=1):
        floor += 1 if c == "(" else -1
        if floor == -1:
            print(i)
            break


if __name__ == "__main__":
    main()
