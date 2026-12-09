# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 20, Task 2.

URL: https://adventofcode.com/2022/day/20
Author: Jose A. Romero
"""

import sys

DECRYPTION_KEY = 811_589_153


def grove_coordinates(numbers: list[int], rounds: int = 10, key: int = DECRYPTION_KEY) -> int:
    """Mix the circular file and sum its grove coordinates.

    Track original indices so equal values remain distinct throughout every mixing round.

    Args:
        numbers: The encrypted numbers, including a zero.
        rounds: The number of complete mixing rounds.
        key: The multiplier applied before mixing.

    Returns:
        The sum of the values 1000, 2000, and 3000 positions after zero.
    """
    values = [number * key for number in numbers]
    order = list(range(len(values)))
    if len(values) > 1:
        for _ in range(rounds):
            for identifier, value in enumerate(values):
                position = order.index(identifier)
                order.pop(position)
                order.insert((position + value) % len(order), identifier)

    zero = order.index(values.index(0))
    return sum(values[order[(zero + offset) % len(order)]] for offset in (1000, 2000, 3000))


def main() -> None:
    """Main entry point.

    Apply the decryption key, mix ten times, and print the grove coordinate sum.
    """
    print(grove_coordinates([int(line) for line in sys.stdin if line.strip()]))


if __name__ == "__main__":
    main()
