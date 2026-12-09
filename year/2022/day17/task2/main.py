# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 17, Task 2.

URL: https://adventofcode.com/2022/day/17
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int]
CHAMBER_WIDTH = 7
INITIAL_SURFACE_DEPTH = 64
SHAPES = (
    ((0, 0), (1, 0), (2, 0), (3, 0)),
    ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2)),
    ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2)),
    ((0, 0), (0, 1), (0, 2), (0, 3)),
    ((0, 0), (1, 0), (0, 1), (1, 1)),
)


def can_move(rock: list[Point], occupied: set[Point], dx: int, dy: int) -> bool:
    """Check whether a rock can move without hitting the chamber or settled rocks.

    Use the same collision rules as part 1, with the floor at height zero.

    Args:
        rock: The falling rock's occupied coordinates.
        occupied: The settled rock coordinates.
        dx: The horizontal displacement.
        dy: The vertical displacement.

    Returns:
        Whether every rock cell remains inside the chamber and avoids collisions.
    """
    return all(0 <= x + dx < CHAMBER_WIDTH and y + dy > 0 and (x + dx, y + dy) not in occupied for x, y in rock)


def surface(occupied: set[Point], height: int, depth: int) -> tuple[int, ...]:
    """Encode the top of the tower independently of its absolute height.

    Store complete rows, including overhangs and cavities, rather than only column heights.

    Args:
        occupied: The settled rock coordinates.
        height: The highest occupied height.
        depth: The number of rows to include.

    Returns:
        The top-down row bitmasks, treating the floor and lower rows as solid.
    """
    return tuple(
        sum(1 << x for x in range(CHAMBER_WIDTH) if y <= 0 or (x, y) in occupied)
        for y in range(height, height - depth, -1)
    )


def tower_height(jets: str, rock_count: int = 1_000_000_000_000) -> int:
    """Simulate rocks and skip verified repetitions of the tower surface.

    Match the next shape, jet index, and top rows. Only skip a cycle if every collision
    check within it stayed inside the recorded surface; otherwise increase its depth.

    Args:
        jets: The nonempty sequence of left and right jet directions.
        rock_count: The number of rocks to settle.

    Returns:
        The tower height after all rocks have settled.
    """
    occupied: set[Point] = set()
    height = 0
    jet_index = 0
    settled = 0
    skipped_height = 0
    skipped = False
    depth = INITIAL_SURFACE_DEPTH
    probes: list[int] = []
    seen: dict[tuple[int, int, tuple[int, ...]], tuple[int, int]] = {}
    while settled < rock_count:
        if not skipped:
            key = settled % len(SHAPES), jet_index, surface(occupied, height, depth)
            if key in seen:
                previous_count, previous_height = seen[key]
                if min(probes[previous_count:]) > previous_height - depth:
                    repeats = (rock_count - settled) // (settled - previous_count)
                    settled += repeats * (settled - previous_count)
                    skipped_height = repeats * (height - previous_height)
                    skipped = True
                    if settled == rock_count:
                        break

                else:
                    depth *= 2
                    seen.clear()

            else:
                seen[key] = settled, height

        rock = [(x + 2, y + height + 4) for x, y in SHAPES[settled % len(SHAPES)]]
        lowest_probe = height + 3
        while True:
            lowest_probe = min(lowest_probe, min(y for _, y in rock) - 1)
            dx = -1 if jets[jet_index] == "<" else 1
            jet_index = (jet_index + 1) % len(jets)
            if can_move(rock, occupied, dx, 0):
                rock = [(x + dx, y) for x, y in rock]

            if not can_move(rock, occupied, 0, -1):
                occupied.update(rock)
                height = max(height, *(y for _, y in rock))
                break

            rock = [(x, y - 1) for x, y in rock]
        probes.append(lowest_probe)
        settled += 1
    return height + skipped_height


def main() -> None:
    """Main entry point.

    Read the repeating jet pattern and print the tower height after one trillion rocks.
    """
    print(tower_height(sys.stdin.read().strip()))


if __name__ == "__main__":
    main()
