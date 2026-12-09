# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 17, Task 1.

URL: https://adventofcode.com/2021/day/17
Author: Jose A. Romero
"""

import re
import sys


def hitting_velocities(text: str) -> set[tuple[int, int]]:
    """Find initial velocities by matching horizontal positions to vertical time windows.

    Args:
        text: The target rectangle, which may lie on either side of the launcher.

    Returns:
        All initial velocity pairs that enter the target.

    Raises:
        ValueError: If infinitely many velocities can reach the target.
    """
    xmin, xmax, ymin, ymax = map(int, re.findall(r"-?\d+", text))
    horizontal = range(min(0, xmin), max(0, xmax) + 1)
    if ymin <= 0 <= ymax and any(
        xmin <= (1 if vx >= 0 else -1) * abs(vx) * (abs(vx) + 1) // 2 <= xmax for vx in horizontal
    ):
        message = "The target admits infinitely many initial velocities"
        raise ValueError(message)

    limit = 2 * max(abs(ymin), abs(ymax)) if not ymin <= 0 <= ymax else max(abs(xmin), abs(xmax))
    hits = set()
    for initial_vx in horizontal:
        x, vx = 0, initial_vx
        for time in range(1, limit + 1):
            x += vx
            vx -= (vx > 0) - (vx < 0)
            if xmin <= x <= xmax:
                fall = time * (time - 1) // 2
                low = -(-(ymin + fall) // time)
                high = (ymax + fall) // time
                hits.update((initial_vx, vy) for vy in range(low, high + 1))

            if (vx == 0 and not xmin <= x <= xmax) or (x > xmax and vx >= 0) or (x < xmin and vx <= 0):
                break

    return hits


def main() -> None:
    """Main entry point.

    Find the greatest trajectory height among velocities that reach the target.
    """
    hits = hitting_velocities(sys.stdin.read())
    print(max(vy * (vy + 1) // 2 if vy > 0 else 0 for _, vy in hits))


if __name__ == "__main__":
    main()
