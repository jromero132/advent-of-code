# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 5, Task 2.

URL: https://adventofcode.com/2015/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the number of nice strings according to the new rules.
    """
    ans = 0
    for line in sys.stdin:
        pair_of_two_letters, letter_between = False, False
        pairs = set()
        for i in range(2, len(line)):
            letter_between |= line[i - 2] == line[i]

            if line[i - 2] == line[i - 1] == line[i]:
                pair_of_two_letters |= line[i - 1 : i + 1] in pairs
                pairs.add(line[i - 2 : i])

            else:
                pairs.add(line[i - 2 : i])
                pair_of_two_letters |= line[i - 1 : i + 1] in pairs

        ans += pair_of_two_letters and letter_between
    print(ans)


if __name__ == "__main__":
    main()
