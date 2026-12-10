# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 19, Task 1.

URL: https://adventofcode.com/2015/day/19
Author: Jose A. Romero
"""

import re
import sys


def main() -> None:
    """Main entry point.

    Count distinct molecules made by applying one replacement.
    """
    replacements = []
    molecule = ""
    for line in sys.stdin:
        if "=>" in line:
            source, target = line.split("=>")
            replacements.append((source.strip(), target.strip()))
        elif line.strip():
            molecule = line.strip()
    tokens = re.findall(r"e|[A-Z][a-z]?", molecule)
    products = set()
    for index, token in enumerate(tokens):
        for source, target in replacements:
            if token == source:
                products.add("".join([*tokens[:index], target, *tokens[index + 1 :]]))
    print(len(products))


if __name__ == "__main__":
    main()
