# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 15, Task 2.

URL: https://adventofcode.com/2020/day/15
Author: Jose A. Romero
"""

import sys
from array import array


def spoken_number(start: list[int], turns: int) -> int:
    """Play the memory game with a compact array of last-seen turn numbers.

    Args:
        start: The starting sequence, including any repeated values.
        turns: The one-based turn to report.

    Returns:
        The number spoken on the requested turn.
    """
    if turns <= len(start):
        return start[turns - 1]

    seen = array("I", [0]) * max(turns, max(start) + 1)
    for turn, number in enumerate(start[:-1], start=1):
        seen[number] = turn

    last = start[-1]
    for turn in range(len(start), turns):
        previous = seen[last]
        seen[last] = turn
        last = turn - previous if previous else 0

    return last


def main() -> None:
    """Main entry point.

    Extend the same last-seen simulation to thirty million turns.
    """
    start = list(map(int, sys.stdin.read().strip().split(",")))
    print(spoken_number(start, 30_000_000))


if __name__ == "__main__":
    main()
