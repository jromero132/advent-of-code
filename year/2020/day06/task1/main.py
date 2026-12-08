# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 6, Task 1.

URL: https://adventofcode.com/2020/day/6
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Sum the numbers of questions answered yes by anyone in each group.
    """
    groups = sys.stdin.read().split("\n\n")
    ans = 0
    for group in groups:
        questions = set()
        for answer in group.split("\n"):
            questions.update(answer)
        ans += len(questions)
    print(ans)


if __name__ == "__main__":
    main()
