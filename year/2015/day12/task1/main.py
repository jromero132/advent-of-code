# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 12, Task 1.

URL: https://adventofcode.com/2015/day/12
Author: Jose A. Romero
"""

import json
import sys


def sum_numbers(value: object) -> int:
    """Return the sum of every integer nested in a JSON value."""
    if type(value) is int:
        return value
    if isinstance(value, list):
        return sum(sum_numbers(item) for item in value)
    if isinstance(value, dict):
        return sum(sum_numbers(item) for item in value.values())
    return 0


def main() -> None:
    """Main entry point.

    Sum every number in the JSON document.
    """
    print(sum_numbers(json.loads(sys.stdin.read())))


if __name__ == "__main__":
    main()
