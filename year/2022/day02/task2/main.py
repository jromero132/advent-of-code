# Copyright (c) 2022 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 2, Task 2.

URL: https://adventofcode.com/2022/day/2
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Choose moves for the requested outcomes and print the strategy score.
    """
    ans = 0
    for line in sys.stdin:
        p1 = ord(line[0]) - ord("A")  # 0=rock ; 1=paper ; 2=scissors
        result = (1 - ord(line[2]) + ord("X")) % 3  # 0=tie ; 1=p1 wins ; 2=p2 wins
        p2 = (3 + p1 - result) % 3  # 0=rock ; 1=paper ; 2=scissors
        ans += p2 + 1 + 3 * ((1 - result) % 3)

    print(ans)


if __name__ == "__main__":
    main()
