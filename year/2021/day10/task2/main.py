# Copyright (c) 2021 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 10, Task 2.

URL: https://adventofcode.com/2021/day/10
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Score incomplete bracket lines and print the median completion score.
    """
    char_value = {
        ")": 1,
        "]": 2,
        "}": 3,
        ">": 4,
    }
    char_reverse = {
        "(": ")",
        "[": "]",
        "{": "}",
        "<": ">",
    }
    ans = []
    for line in sys.stdin:
        stack, valid = [], True
        for c in line.strip():
            if c in ("(", "[", "{", "<"):
                stack.append(c)
            elif not stack or c != char_reverse[stack.pop()]:
                valid = False
                break

        if valid and stack:
            ans.append(0)
            for c in stack[::-1]:
                ans[-1] *= 5
                ans[-1] += char_value[char_reverse[c]]

    print(sorted(ans)[len(ans) // 2])


if __name__ == "__main__":
    main()
