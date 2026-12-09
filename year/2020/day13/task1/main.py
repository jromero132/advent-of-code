# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 13, Task 1.

URL: https://adventofcode.com/2020/day/13
Author: Jose A. Romero
"""

import sys
from math import gcd


def parse_schedule(text: str) -> tuple[int, list[tuple[int, int]]]:
    """Read the earliest departure and active buses with their offsets.

    Args:
        text: The two-line departure schedule.

    Returns:
        The earliest departure time and offset/bus pairs.
    """
    earliest, schedule = text.strip().splitlines()
    return int(earliest), [(offset, int(bus)) for offset, bus in enumerate(schedule.split(",")) if bus != "x"]


def aligned_departure(buses: list[tuple[int, int]]) -> int:
    """Combine departure congruences, including compatible non-coprime bus periods.

    Args:
        buses: Each active bus's required time offset and period.

    Returns:
        The smallest nonnegative timestamp satisfying every offset.

    Raises:
        ValueError: If the departure requirements are inconsistent.
    """
    time, period = 0, 1
    for offset, bus in buses:
        divisor = gcd(period, bus)
        difference = -offset - time
        if difference % divisor:
            message = "The bus departure requirements are inconsistent"
            raise ValueError(message)

        reduced = bus // divisor
        multiple = difference // divisor * pow(period // divisor, -1, reduced) % reduced
        time += period * multiple
        period *= reduced
        time %= period

    return time


def main() -> None:
    """Main entry point.

    Find the earliest usable bus and multiply its period by the wait.
    """
    earliest, buses = parse_schedule(sys.stdin.read())
    wait, bus = min(((-earliest) % bus, bus) for _, bus in buses)
    print(wait * bus)


if __name__ == "__main__":
    main()
