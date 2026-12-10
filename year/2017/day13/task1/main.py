# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 13, Task 1.

URL: https://adventofcode.com/2017/day/13
Author: Jose A. Romero
"""

import sys


def parse_firewall(text: str) -> dict[int, int]:
    """Parse firewall layer depths and scanner ranges."""
    return {
        int(layer.strip()): int(depth.strip())
        for line in text.splitlines()
        if line.strip()
        for layer, depth in (line.split(":"),)
    }


def main() -> None:
    """Main entry point.

    Calculate and print the severity of traversing the firewall immediately.
    """
    firewall = parse_firewall(sys.stdin.read())
    severity = sum(layer * depth for layer, depth in firewall.items() if depth == 1 or layer % (2 * (depth - 1)) == 0)
    print(severity)


if __name__ == "__main__":
    main()
