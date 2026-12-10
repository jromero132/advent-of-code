# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 14, Task 1.

URL: https://adventofcode.com/2018/day/14
Author: Jose A. Romero
"""

import sys

SCORE_BASE = 10


def main() -> None:
    """Main entry point.

    Print the ten recipes immediately after the requested number.
    """
    count = int(sys.stdin.read().strip())
    scores = [3, 7]
    first, second = 0, 1
    while len(scores) < count + 10:
        total = scores[first] + scores[second]
        if total >= SCORE_BASE:
            scores.append(1)
        scores.append(total % 10)
        first = (first + scores[first] + 1) % len(scores)
        second = (second + scores[second] + 1) % len(scores)
    print("".join(map(str, scores[count : count + 10])))


if __name__ == "__main__":
    main()
