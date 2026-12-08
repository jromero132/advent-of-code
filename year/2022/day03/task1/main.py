# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 3, Task 1.

URL: https://adventofcode.com/2022/day/3
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Find the item shared by each rucksack's compartments and sum its priority.
    """
    ans = 0
    for rucksack in sys.stdin:
        mid = len(rucksack) // 2
        # get repeated elements in both halves
        repeated_elements = set(rucksack[:mid]).intersection(rucksack[mid:])
        char = next(iter(repeated_elements))  # get the only repeated character

        # get 1...26 if character is in a...z otherwise get 27...52 (since A...Z is in 65...90)
        ans += ord(char) - 96 if char >= "a" else ord(char) - 64 + 26
    print(ans)


if __name__ == "__main__":
    main()
