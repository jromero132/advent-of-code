# Copyright (c) 2018 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 9, Task 2.

URL: https://adventofcode.com/2018/day/9
Author: Jose A. Romero
"""

import sys
from collections import deque


def main() -> None:
    """Main entry point.

    Simulate the extended marble game and print the highest score.
    """
    line = sys.stdin.read().strip().split()
    players, marbles = int(line[0]), int(line[-2]) * 100
    scores, board = [0] * players, deque([0])
    for marble in range(1, marbles + 1):
        if marble % 23 == 0:
            board.rotate(7)
            scores[marble % players] += marble + board.pop()
            board.rotate(-1)
        else:
            board.rotate(-1)
            board.append(marble)

    print(max(scores))


if __name__ == "__main__":
    main()
