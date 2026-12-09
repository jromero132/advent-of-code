# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 15, Task 2.

URL: https://adventofcode.com/2022/day/15
Author: Jose A. Romero
"""

import re
import sys

Sensor = tuple[int, int, int]
MAX_SAMPLE_SENSORS = 14
TUNING_MULTIPLIER = 4_000_000


def parse_report(lines: list[str]) -> list[Sensor]:
    """Parse sensor coverage from the report.

    Represent each sensor's diamond-shaped coverage by its Manhattan radius, as in part 1.

    Args:
        lines: The sensor and closest-beacon reports.

    Returns:
        The sensor coordinates and Manhattan radii.
    """
    sensors = []
    for line in lines:
        if not line.strip():
            continue

        x, y, bx, by = map(int, re.findall(r"-?\d+", line))
        sensors.append((x, y, abs(x - bx) + abs(y - by)))
    return sensors


def find_beacon(sensors: list[Sensor], limit: int) -> tuple[int, int]:
    """Locate the unique uncovered position in the bounded search area.

    Check intersections of the lines just outside sensor diamonds and the search boundaries.
    Include neighboring integer points around fractional intersections to preserve narrow gaps.
    The puzzle guarantees that only one position is uncovered.

    Args:
        sensors: The sensor coordinates and Manhattan radii.
        limit: The inclusive maximum X and Y coordinate; both minima are zero.

    Returns:
        The distress beacon's X and Y coordinates.

    Raises:
        ValueError: If the candidates do not identify exactly one uncovered position.
    """
    rising = set()
    falling = set()
    for x, y, radius in sensors:
        distance = radius + 1
        rising.update((x + y - distance, x + y + distance))
        falling.update((x - y - distance, x - y + distance))

    candidates = {(0, 0), (0, limit), (limit, 0), (limit, limit)}
    for diagonal in rising:
        candidates.update(((0, diagonal), (limit, diagonal - limit), (diagonal, 0), (diagonal - limit, limit)))

    for diagonal in falling:
        candidates.update(((0, -diagonal), (limit, limit - diagonal), (diagonal, 0), (diagonal + limit, limit)))

    for total in rising:
        for difference in falling:
            x, y = (total + difference) // 2, (total - difference) // 2
            candidates.add((x, y))
            if (total + difference) % 2:
                candidates.update(((x + 1, y), (x, y + 1), (x + 1, y + 1)))

    uncovered = [
        (x, y)
        for x, y in candidates
        if 0 <= x <= limit and 0 <= y <= limit and all(abs(x - sx) + abs(y - sy) > radius for sx, sy, radius in sensors)
    ]
    if len(uncovered) != 1:
        message = "Expected exactly one uncovered beacon position"
        raise ValueError(message)
    return uncovered[0]


def main() -> None:
    """Main entry point.

    Find the beacon within the sample or personal-input bounds and print its tuning frequency.
    """
    sensors = parse_report(sys.stdin.read().splitlines())
    limit = 20 if len(sensors) <= MAX_SAMPLE_SENSORS else 4_000_000
    x, y = find_beacon(sensors, limit)
    print(x * TUNING_MULTIPLIER + y)


if __name__ == "__main__":
    main()
