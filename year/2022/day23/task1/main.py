# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 23, Task 1.

URL: https://adventofcode.com/2022/day/23
Author: Jose A. Romero
"""

import sys
from collections import Counter

Point = tuple[int, int]
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def move_elves(elves: set[Point], round_index: int) -> set[Point]:
    """Execute one simultaneous proposal-and-movement round.

    Check each neighbor once, rotate priorities, and cancel conflicting proposals.

    Args:
        elves: The current elf positions.
        round_index: The zero-based round number.

    Returns:
        The elf positions after all uncontested moves.
    """
    proposals = {}
    priorities = tuple((round_index + offset) % len(DIRECTIONS) for offset in range(len(DIRECTIONS)))
    for r, c in elves:
        nw, n, ne = (r - 1, c - 1) in elves, (r - 1, c) in elves, (r - 1, c + 1) in elves
        w, e = (r, c - 1) in elves, (r, c + 1) in elves
        sw, s, se = (r + 1, c - 1) in elves, (r + 1, c) in elves, (r + 1, c + 1) in elves
        free = (not (nw or n or ne), not (sw or s or se), not (nw or w or sw), not (ne or e or se))
        if all(free):
            continue

        for direction in priorities:
            if free[direction]:
                dr, dc = DIRECTIONS[direction]
                proposals[r, c] = r + dr, c + dc
                break

    counts = Counter(proposals.values())
    return {proposals[elf] if elf in proposals and counts[proposals[elf]] == 1 else elf for elf in elves}


def empty_ground(elves: set[Point]) -> int:
    """Measure the empty tiles inside the elves' bounding rectangle.

    Args:
        elves: The elf positions.

    Returns:
        The bounding area minus the number of elves, or zero for an empty grove.
    """
    if not elves:
        return 0

    rows, columns = zip(*elves, strict=True)
    return (max(rows) - min(rows) + 1) * (max(columns) - min(columns) + 1) - len(elves)


def main() -> None:
    """Main entry point.

    Simulate ten rounds and print the empty ground inside the elves' bounding rectangle.
    """
    elves = {(r, c) for r, row in enumerate(sys.stdin) for c, tile in enumerate(row.strip()) if tile == "#"}
    for round_index in range(10):
        elves = move_elves(elves, round_index)

    print(empty_ground(elves))


if __name__ == "__main__":
    main()
