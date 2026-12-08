# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 8, Task 2.

URL: https://adventofcode.com/2026/day/8
Author: Jose A. Romero
"""

import sys
from math import isqrt


def get_character(seed: str, index: int) -> str:
    """Find a character in the extended string without constructing it.

    Trace each appended character backward through the reversed slice that produced it.

    Args:
        seed: Nonempty initial string.
        index: Zero-based position in the extended string.

    Returns:
        The character at the requested position.
    """
    if len(seed) == 1:
        return seed

    while index >= len(seed):
        distance = index - len(seed)
        step = (isqrt(8 * distance + 1) - 1) // 2 + 1
        previous_length = len(seed) + step * (step - 1) // 2
        index = 2 * step - 2 - (index - previous_length)
    return seed[index]


def main() -> None:
    """Main entry point.

    Print the password after applying the additional starting-position offset.
    """
    start_offset = 100000000000000

    _, seed = sys.stdin.readline().strip().split()
    _, _, password_start = sys.stdin.readline().strip().split()
    password_start = int(password_start) + start_offset - 1
    _, _, password_length = sys.stdin.readline().strip().split()
    password_length = int(password_length)

    print("".join(get_character(seed, index) for index in range(password_start, password_start + password_length)))


if __name__ == "__main__":
    main()
