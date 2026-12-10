# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 16, Task 1.

URL: https://adventofcode.com/2017/day/16
Author: Jose A. Romero
"""

import sys

SAMPLE_MOVE_LIMIT = 3


def dance(moves: list[str], lineup: list[str]) -> list[str]:
    """Apply one complete spin, exchange, and partner dance to the lineup."""
    for move in moves:
        if move[0] == "s":
            amount = int(move[1:])
            lineup = lineup[-amount:] + lineup[:-amount]
        elif move[0] == "x":
            first, second = map(int, move[1:].split("/"))
            lineup[first], lineup[second] = lineup[second], lineup[first]
        else:
            first, second = move[1:].split("/")
            first_index = lineup.index(first)
            second_index = lineup.index(second)
            lineup[first_index], lineup[second_index] = (
                lineup[second_index],
                lineup[first_index],
            )
    return lineup


def main() -> None:
    """Main entry point.

    Perform the dance once and print the final program order.
    """
    moves = sys.stdin.read().strip().split(",")
    size = 5 if len(moves) <= SAMPLE_MOVE_LIMIT else 16
    print("".join(dance(moves, [chr(ord("a") + index) for index in range(size)])))


if __name__ == "__main__":
    main()
