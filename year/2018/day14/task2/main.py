# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 14, Task 2.

URL: https://adventofcode.com/2018/day/14
Author: Jose A. Romero
"""

import sys

SCORE_BASE = 10


def main() -> None:
    """Main entry point.

    Find how many recipes appear before the requested sequence.
    """
    target = bytes(map(int, sys.stdin.read().strip()))
    scores = bytearray((3, 7))
    initial_index = bytes(scores).find(target)
    if initial_index >= 0:
        print(initial_index)
        return
    first, second = 0, 1
    while True:
        total = scores[first] + scores[second]
        appended = (1, total - SCORE_BASE) if total >= SCORE_BASE else (total,)
        for score in appended:
            scores.append(score)
            if scores[-len(target) :] == target:
                print(len(scores) - len(target))
                return
        first = (first + scores[first] + 1) % len(scores)
        second = (second + scores[second] + 1) % len(scores)


if __name__ == "__main__":
    main()
