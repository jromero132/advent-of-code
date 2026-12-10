# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 16, Task 2.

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


def after_repetitions(moves: list[str], lineup: list[str], repeats: int) -> list[str]:
    """Use repeated-state detection to find the lineup after many dances."""
    seen: dict[tuple[str, ...], int] = {}
    iteration = 0
    while iteration < repeats:
        state = tuple(lineup)
        if state in seen:
            cycle_length = iteration - seen[state]
            remaining = (repeats - iteration) % cycle_length
            for _ in range(remaining):
                lineup = dance(moves, lineup)
            return lineup
        seen[state] = iteration
        lineup = dance(moves, lineup)
        iteration += 1
    return lineup


def main() -> None:
    """Main entry point.

    Print the lineup after one billion repetitions of the dance.
    """
    moves = sys.stdin.read().strip().split(",")
    size = 5 if len(moves) <= SAMPLE_MOVE_LIMIT else 16
    lineup = [chr(ord("a") + index) for index in range(size)]
    print("".join(after_repetitions(moves, lineup, 1_000_000_000)))


if __name__ == "__main__":
    main()
