# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 2, Task 1.

URL: https://adventofcode.com/2018/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of strings from standard input, representing box IDs, and prints the checksum
    calculated as the product of the number of IDs containing exactly two of any letter and the
    number of IDs containing exactly three of any letter.
    """
    len_of_2_letters, len_of_3_letters = 2, 3

    two_letters, three_letters = 0, 0
    for line in sys.stdin:
        cnt = {}
        for c in line:
            cnt[c] = cnt.get(c, 0) + 1

        two_letters += any(v == len_of_2_letters for v in cnt.values())
        three_letters += any(v == len_of_3_letters for v in cnt.values())

    print(two_letters * three_letters)


if __name__ == "__main__":
    main()
