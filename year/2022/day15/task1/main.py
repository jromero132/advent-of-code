# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 15, Task 1.

URL: https://adventofcode.com/2022/day/15
Author: Jose A. Romero
"""

import re
import sys

Sensor = tuple[int, int, int]
MAX_SAMPLE_SENSORS = 14


def parse_report(lines: list[str]) -> tuple[list[Sensor], set[tuple[int, int]]]:
    """Parse sensor coverage and known beacon positions.

    Represent each sensor's diamond-shaped coverage by its Manhattan radius.

    Args:
        lines: The sensor and closest-beacon reports.

    Returns:
        The sensor coordinates and radii, followed by the distinct beacon positions.
    """
    sensors = []
    beacons = set()
    for line in lines:
        if not line.strip():
            continue

        x, y, bx, by = map(int, re.findall(r"-?\d+", line))
        sensors.append((x, y, abs(x - bx) + abs(y - by)))
        beacons.add((bx, by))
    return sensors, beacons


def count_excluded(sensors: list[Sensor], beacons: set[tuple[int, int]], row: int) -> int:
    """Count positions on a row that cannot contain an unknown beacon.

    Merge the sensors' inclusive coverage intervals and subtract known beacons on the row.

    Args:
        sensors: The sensor coordinates and Manhattan radii.
        beacons: The known beacon positions.
        row: The Y coordinate to examine.

    Returns:
        The number of covered positions excluding known beacons.
    """
    intervals = []
    for x, y, radius in sensors:
        reach = radius - abs(y - row)
        if reach >= 0:
            intervals.append((x - reach, x + reach))

    total = 0
    right = None
    for start, end in sorted(intervals):
        if right is None or start > right + 1:
            total += end - start + 1

        elif end > right:
            total += end - right

        right = end if right is None else max(right, end)
    return total - sum(by == row for _, by in beacons)


def main() -> None:
    """Main entry point.

    Read the report and count excluded positions on the sample or personal-input row.
    """
    sensors, beacons = parse_report(sys.stdin.read().splitlines())
    row = 10 if len(sensors) <= MAX_SAMPLE_SENSORS else 2_000_000
    print(count_excluded(sensors, beacons, row))


if __name__ == "__main__":
    main()
