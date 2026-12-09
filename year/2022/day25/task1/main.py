# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 25, Task 1.

URL: https://adventofcode.com/2022/day/25
Author: Jose A. Romero
"""

import sys

DIGITS = {"=": -2, "-": -1, "0": 0, "1": 1, "2": 2}


def from_snafu(number: str) -> int:
    """Convert a balanced base-five SNAFU number to an integer.

    Args:
        number: The SNAFU digits, from most to least significant.

    Returns:
        The represented decimal integer.
    """
    value = 0
    for digit in number:
        value = value * 5 + DIGITS[digit]
    return value


def to_snafu(value: int) -> str:
    """Convert an integer to balanced base five.

    Shift the remainder range to minus two through two, carrying into the next digit.

    Args:
        value: The integer to convert, including zero or negative values.

    Returns:
        The canonical SNAFU representation.
    """
    digits = []
    while value:
        value, remainder = divmod(value + 2, 5)
        digits.append("=-012"[remainder])
    return "".join(reversed(digits)) or "0"


def main() -> None:
    """Main entry point.

    Sum the fuel requirements and print their total in SNAFU notation.
    """
    print(to_snafu(sum(from_snafu(line.strip()) for line in sys.stdin if line.strip())))


if __name__ == "__main__":
    main()
