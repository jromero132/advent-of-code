# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 10, Task 1.

URL: https://adventofcode.com/2021/day/10
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Find the first invalid closing bracket in each corrupted line and sum its score.
    """
    char_value = {
        ")": 3,
        "]": 57,
        "}": 1197,
        ">": 25137,
    }
    char_reverse = {
        "(": ")",
        "[": "]",
        "{": "}",
        "<": ">",
    }
    ans = 0
    for line in sys.stdin:
        stack = []
        for c in line.strip():
            if c in ("(", "[", "{", "<"):
                stack.append(c)
            elif not stack or c != char_reverse[stack.pop()]:
                ans += char_value[c]
                break

    print(ans)


if __name__ == "__main__":
    main()
