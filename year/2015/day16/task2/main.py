# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 16, Task 2.

URL: https://adventofcode.com/2015/day/16
Author: Jose A. Romero
"""

import re
import sys

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}


def matches(key: str, value: int) -> bool:
    """Return whether a property matches the updated comparison rules."""
    if key in {"cats", "trees"}:
        return value > TARGET[key]
    if key in {"pomeranians", "goldfish"}:
        return value < TARGET[key]
    return value == TARGET[key]


def main() -> None:
    """Main entry point.

    Find the Sue whose properties match the revised reference rules.
    """
    for line in sys.stdin:
        sue = int(re.match(r"Sue (\d+):", line).group(1))
        properties = {key: int(value) for key, value in re.findall(r"(\w+): (\d+)", line.split(":", 1)[1])}
        if all(matches(key, value) for key, value in properties.items()):
            print(sue)
            return
    raise ValueError


if __name__ == "__main__":
    main()
