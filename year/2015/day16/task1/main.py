# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 16, Task 1.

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


def main() -> None:
    """Main entry point.

    Find the Sue whose known properties match the reference exactly.
    """
    for line in sys.stdin:
        sue = int(re.match(r"Sue (\d+):", line).group(1))
        properties = {key: int(value) for key, value in re.findall(r"(\w+): (\d+)", line.split(":", 1)[1])}
        if all(TARGET[key] == value for key, value in properties.items()):
            print(sue)
            return
    raise ValueError


if __name__ == "__main__":
    main()
