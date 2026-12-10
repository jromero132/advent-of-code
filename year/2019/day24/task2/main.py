# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 24, Task 2.

URL: https://adventofcode.com/2019/day/24
Author: Jose A. Romero
"""

import sys
from collections import Counter

SIZE = 5
CENTER = SIZE // 2
STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))
BIRTH_COUNTS = (1, 2)
Point = tuple[int, int, int]


def initial_bugs(text: str) -> set[Point]:
    """Read bug coordinates at the initial recursion depth.

    Args:
        text: The five-by-five scan.

    Returns:
        The infested row, column and depth coordinates.
    """
    return {(r, c, 0) for r, line in enumerate(text.splitlines()) for c, cell in enumerate(line) if cell == "#"}


def adjacent(point: Point, *, recursive: bool = False) -> list[Point]:
    """Find flat neighbors or cross-depth neighbors around the recursive center.

    Args:
        point: The bug coordinate.
        recursive: Whether to follow the nested-grid topology.

    Returns:
        The adjacent tile coordinates.
    """
    row, column, depth = point
    result = []
    for dr, dc in STEPS:
        nr, nc = row + dr, column + dc
        if recursive and (nr, nc) == (CENTER, CENTER):
            result.extend(
                (r, c, depth + 1)
                for r in range(SIZE)
                for c in range(SIZE)
                if (dr == 1 and r == 0)
                or (dr == -1 and r == SIZE - 1)
                or (dc == 1 and c == 0)
                or (dc == -1 and c == SIZE - 1)
            )

        elif 0 <= nr < SIZE and 0 <= nc < SIZE:
            result.append((nr, nc, depth))

        elif recursive:
            result.append((CENTER + dr, CENTER + dc, depth - 1))

    return result


def evolve(bugs: set[Point], *, recursive: bool = False) -> set[Point]:
    """Apply one simultaneous birth-and-survival update.

    Args:
        bugs: The currently infested tiles.
        recursive: Whether to use recursive adjacency.

    Returns:
        The next minute's infested tiles.
    """
    counts = Counter(neighbor for point in bugs for neighbor in adjacent(point, recursive=recursive))
    return {point for point, count in counts.items() if count == 1 or (count in BIRTH_COUNTS and point not in bugs)}


def biodiversity(text: str) -> int:
    """Find the first repeated flat layout and calculate its biodiversity bit mask.

    Args:
        text: The initial scan.

    Returns:
        The first repeated layout's biodiversity.
    """
    bugs = initial_bugs(text)
    seen = set()
    while True:
        rating = sum(1 << (r * SIZE + c) for r, c, _ in bugs)
        if rating in seen:
            return rating

        seen.add(rating)
        bugs = evolve(bugs)


def recursive_bugs(text: str, minutes: int) -> int:
    """Simulate recursive grids, excluding the center portal from the bug population.

    Args:
        text: The initial scan.
        minutes: The number of simultaneous updates.

    Returns:
        The number of bugs across every populated depth.
    """
    bugs = initial_bugs(text) - {(CENTER, CENTER, 0)}
    for _ in range(minutes):
        bugs = evolve(bugs, recursive=True)
    return len(bugs)


def main() -> None:
    """Main entry point.

    Extend neighbor counting across recursive grids for two hundred minutes.
    """
    print(recursive_bugs(sys.stdin.read(), 200))


if __name__ == "__main__":
    main()
