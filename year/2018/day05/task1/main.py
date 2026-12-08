# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 5, Task 1.

URL: https://adventofcode.com/2018/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a polymer string from standard input and prints the length of the polymer after all
    possible reactions have been completed.
    """
    offset_between_upper_and_lower = ord("a") - ord("A")  # "a" - "A" = 32

    line = sys.stdin.readline().strip()
    stack, idx = [], 0
    while idx < len(line):
        # Check if there are units to react at the left and they can react, since A...Z => 65...90
        # and a...z => 97...122 so 'A' - 'a' = -32 and 'a' - 'A' = 32 and so on.
        # The units are stored in a stack so I can easily access them from the latest to the newest
        # stored, i.e. from right to left.
        if stack and abs(ord(stack[-1]) - ord(line[idx])) == offset_between_upper_and_lower:
            stack.pop()

        else:
            stack.append(line[idx])

        idx += 1

    print(len(stack))


if __name__ == "__main__":
    main()
