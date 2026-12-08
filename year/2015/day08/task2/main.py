# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 8, Task 2.

URL: https://adventofcode.com/2015/day/8
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the difference between the number of characters in memory and the number of characters
    of code.
    """
    chars_of_code, chars_in_memory = 0, 0
    for line in (line.strip() for line in sys.stdin):
        chars_of_code += len(line)
        chars_in_memory += 2  # the surrounding double quotes
        for c in line:
            chars_in_memory += 1
            if c in ("\\", '"'):
                chars_in_memory += 1

    print(chars_in_memory - chars_of_code)


if __name__ == "__main__":
    main()
