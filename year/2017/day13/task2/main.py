# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 13, Task 2.

URL: https://adventofcode.com/2017/day/13
Author: Jose A. Romero
"""

import math
import sys


def parse_firewall(text: str) -> dict[int, int]:
    """Parse firewall layer depths and scanner ranges."""
    return {
        int(layer.strip()): int(depth.strip())
        for line in text.splitlines()
        if line.strip()
        for layer, depth in (line.split(":"),)
    }


def safe_delay(firewall: dict[int, int]) -> int:
    """Return the first safe delay, or -1 when every delay in a period is caught."""
    if any(depth == 1 for depth in firewall.values()):
        return -1
    periods = [2 * (depth - 1) for depth in firewall.values()]
    period = math.lcm(*periods) if periods else 1
    for delay in range(period):
        if all((delay + layer) % (2 * (depth - 1)) for layer, depth in firewall.items()):
            return delay
    return -1


def main() -> None:
    """Main entry point.

    Find and print the smallest delay that lets the packet cross without being caught.
    """
    print(safe_delay(parse_firewall(sys.stdin.read())))


if __name__ == "__main__":
    main()
