# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 24, Task 1.

URL: https://adventofcode.com/2023/day/24
Author: Jose A. Romero
"""

import sys
from itertools import combinations

Hailstone = tuple[int, int, int, int]
MAX_SAMPLE_HAILSTONES = 5
SAMPLE_AREA = (7, 27)
PUZZLE_AREA = (200_000_000_000_000, 400_000_000_000_000)


def parse_hailstone(line: str) -> Hailstone:
    """Parse a hailstone's position and velocity.

    Keep the horizontal coordinates and velocities, ignoring the Z axis.

    Args:
        line: A position and velocity separated by an at sign.

    Returns:
        The X and Y position followed by the X and Y velocity.
    """
    position, velocity = line.split("@")
    x, y, _ = map(int, position.split(","))
    vx, vy, _ = map(int, velocity.split(","))
    return x, y, vx, vy


def crosses_in_area(first: Hailstone, second: Hailstone, lower: int, upper: int) -> bool:
    """Check whether two paths cross in the test area.

    Use integer arithmetic to compare the intersection coordinates and times exactly.
    Parallel paths have no unique crossing and are not counted.

    Args:
        first: The first hailstone's position and velocity.
        second: The second hailstone's position and velocity.
        lower: The inclusive minimum X and Y coordinate.
        upper: The inclusive maximum X and Y coordinate.

    Returns:
        Whether the paths cross within the area at nonnegative times for both hailstones.
    """
    x1, y1, vx1, vy1 = first
    x2, y2, vx2, vy2 = second
    dx, dy = x2 - x1, y2 - y1
    denominator = vx1 * vy2 - vy1 * vx2
    if denominator == 0:
        return False

    first_time = dx * vy2 - dy * vx2
    second_time = dx * vy1 - dy * vx1
    if denominator < 0:
        denominator, first_time, second_time = -denominator, -first_time, -second_time

    if first_time < 0 or second_time < 0:
        return False

    x = x1 * denominator + vx1 * first_time
    y = y1 * denominator + vy1 * first_time
    return lower * denominator <= x <= upper * denominator and lower * denominator <= y <= upper * denominator


def main() -> None:
    """Main entry point.

    Count future path crossings in the appropriate test area.
    """
    hailstones = [parse_hailstone(line) for line in sys.stdin if line.strip()]
    lower, upper = SAMPLE_AREA if len(hailstones) <= MAX_SAMPLE_HAILSTONES else PUZZLE_AREA
    print(sum(crosses_in_area(first, second, lower, upper) for first, second in combinations(hailstones, 2)))


if __name__ == "__main__":
    main()
