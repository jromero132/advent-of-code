# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 10, Task 2.

URL: https://adventofcode.com/2015/day/10
Author: Jose A. Romero
"""

import sys


def look_and_say(sequence: str, iterations: int) -> str:
    """Return the sequence after applying look-and-say the requested times."""
    for _ in range(iterations):
        pieces = []
        count = 1
        for index in range(1, len(sequence)):
            if sequence[index] == sequence[index - 1]:
                count += 1
            else:
                pieces.extend((str(count), sequence[index - 1]))
                count = 1
        if sequence:
            pieces.extend((str(count), sequence[-1]))
        sequence = "".join(pieces)
    return sequence


def main() -> None:
    """Main entry point.

    Compute the length of the sequence after 50 iterations of the look-and-say process.
    """
    print(len(look_and_say(sys.stdin.read().strip(), 50)))


if __name__ == "__main__":
    main()
