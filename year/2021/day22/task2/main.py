# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 22, Task 2.

URL: https://adventofcode.com/2021/day/22
Author: Jose A. Romero
"""

import re
import sys
from collections import Counter
from math import prod

Cuboid = tuple[int, int, int, int, int, int]


def intersect(left: Cuboid, right: Cuboid) -> Cuboid | None:
    """Intersect two inclusive cuboids.

    Args:
        left: The first cuboid's minimum and maximum on each axis.
        right: The second cuboid in the same format.

    Returns:
        The shared cuboid, or no intersection.
    """
    box = (
        max(left[0], right[0]),
        min(left[1], right[1]),
        max(left[2], right[2]),
        min(left[3], right[3]),
        max(left[4], right[4]),
        min(left[5], right[5]),
    )
    return box if all(box[i] <= box[i + 1] for i in (0, 2, 4)) else None


def reboot(text: str, limit: int | None = None) -> int:
    """Apply reboot steps with signed inclusion-exclusion cuboids.

    Args:
        text: The ordered on and off instructions.
        limit: The initialization bound, or no clipping for the full reactor.

    Returns:
        The exact number of enabled unit cubes.
    """
    cuboids = Counter()
    for line in text.splitlines():
        if not line.strip():
            continue

        box = tuple(map(int, re.findall(r"-?\d+", line)))
        if limit is not None:
            box = intersect(box, (-limit, limit, -limit, limit, -limit, limit))
            if box is None:
                continue

        changes = Counter()
        for previous, coefficient in cuboids.items():
            overlap = intersect(previous, box)
            if overlap is not None:
                changes[overlap] -= coefficient

        if line.startswith("on "):
            changes[box] += 1

        cuboids.update(changes)
        cuboids = Counter({previous: coefficient for previous, coefficient in cuboids.items() if coefficient})

    return sum(coefficient * prod(box[i + 1] - box[i] + 1 for i in (0, 2, 4)) for box, coefficient in cuboids.items())


def main() -> None:
    """Main entry point.

    Reuse signed cuboids without clipping, even for enormous reactor coordinates.
    """
    print(reboot(sys.stdin.read()))


if __name__ == "__main__":
    main()
