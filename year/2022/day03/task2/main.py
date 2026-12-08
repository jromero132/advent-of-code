# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 3, Task 2.

URL: https://adventofcode.com/2022/day/3
Author: Jose A. Romero
"""

import string
import sys


def main() -> None:
    """Main entry point.

    Find the shared badge for each elf group and sum badge priorities.
    """
    ans = 0
    repeated_elements = set(string.ascii_letters)
    for i, rucksack in enumerate(sys.stdin, start=1):
        repeated_elements = repeated_elements.intersection(rucksack)

        if i % 3 == 0:
            char = next(iter(repeated_elements))  # get the only repeated character
            # get 1...26 if character is in a...z otherwise get 27...52 (since A...Z is in 65..90)
            ans += ord(char) - 96 if char >= "a" else ord(char) - 64 + 26
            repeated_elements = set(string.ascii_letters)
    print(ans)


if __name__ == "__main__":
    main()
