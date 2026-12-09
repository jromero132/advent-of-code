# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 23, Task 1.

URL: https://adventofcode.com/2020/day/23
Author: Jose A. Romero
"""

import sys
from itertools import pairwise


def play_cups(labels: list[int], moves: int, total: int | None = None) -> list[int]:
    """Splice three-cup chains using an array of clockwise successor labels.

    Args:
        labels: The initial permutation of consecutive positive cup labels.
        moves: The number of moves to simulate.
        total: The final cup count, appending larger labels when necessary.

    Returns:
        The clockwise successor of each label, indexed by label.
    """
    total = len(labels) if total is None else total
    following = [0] * (total + 1)

    for left, right in pairwise(labels):
        following[left] = right

    if total > len(labels):
        following[labels[-1]] = len(labels) + 1

        for label in range(len(labels) + 1, total):
            following[label] = label + 1

        following[total] = labels[0]

    else:
        following[labels[-1]] = labels[0]

    current = labels[0]
    for _ in range(moves):
        first = following[current]
        second = following[first]
        third = following[second]
        following[current] = following[third]
        destination = current - 1 or total

        while destination in (first, second, third):
            destination = destination - 1 or total

        following[third] = following[destination]
        following[destination] = first
        current = following[current]

    return following


def main() -> None:
    """Main entry point.

    Play one hundred moves and read the labels clockwise after cup one.
    """
    following = play_cups(list(map(int, sys.stdin.read().strip())), 100)
    result = []
    current = following[1]

    while current != 1:
        result.append(str(current))
        current = following[current]

    print("".join(result))


if __name__ == "__main__":
    main()
