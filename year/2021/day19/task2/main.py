# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 19, Task 2.

URL: https://adventofcode.com/2021/day/19
Author: Jose A. Romero
"""

import sys
from collections import Counter, deque
from itertools import combinations, permutations, product
from math import prod

Point = tuple[int, int, int]
MIN_OVERLAP = 12


def orientations(points: set[Point]) -> list[list[Point]]:
    """Generate the twenty-four proper rotations, excluding reflections.

    Args:
        points: A scanner's beacon coordinates.

    Returns:
        The rotated beacon lists in all right-handed orientations.
    """
    rotated = []
    for axes in permutations(range(3)):
        parity = (-1) ** sum(axes[i] > axes[j] for i in range(3) for j in range(i + 1, 3))
        rotated.extend(
            [(p[axes[0]] * signs[0], p[axes[1]] * signs[1], p[axes[2]] * signs[2]) for p in points]
            for signs in product((-1, 1), repeat=3)
            if parity * prod(signs) == 1
        )
    return rotated


def align(reference: set[Point], rotations: list[list[Point]]) -> tuple[set[Point], Point] | None:
    """Find a rotation and translation with at least twelve overlapping beacons.

    Args:
        reference: An already positioned scanner's beacons.
        rotations: Every rotation of the scanner to align.

    Returns:
        The transformed beacons and scanner position, or no match.
    """
    for rotated in rotations:
        offsets = Counter((ax - bx, ay - by, az - bz) for ax, ay, az in reference for bx, by, bz in rotated)
        if not offsets:
            continue

        offset, count = offsets.most_common(1)[0]
        if count >= MIN_OVERLAP:
            dx, dy, dz = offset
            return {(x + dx, y + dy, z + dz) for x, y, z in rotated}, offset

    return None


def map_scanners(text: str) -> tuple[set[Point], list[Point]]:
    """Align the connected scanner reports, pruning impossible pairs by distances.

    Args:
        text: The scanner reports in their local coordinate systems.

    Returns:
        All unique beacons and the scanner positions relative to scanner zero.

    Raises:
        ValueError: If some reports cannot be connected by twelve-beacon overlaps.
    """
    scanners = [
        {tuple(map(int, line.split(","))) for line in block.splitlines()[1:] if line.strip()}
        for block in text.strip().split("\n\n")
    ]
    distances = [
        Counter(sum((a - b) ** 2 for a, b in zip(left, right, strict=True)) for left, right in combinations(scan, 2))
        for scan in scanners
    ]
    rotations = [orientations(scan) for scan in scanners]
    positioned = {0: scanners[0]}
    positions = [(0, 0, 0)]
    remaining = set(range(1, len(scanners)))
    queue = deque([0])
    required_pairs = MIN_OVERLAP * (MIN_OVERLAP - 1) // 2
    while queue:
        reference = queue.popleft()
        for index in tuple(remaining):
            if sum((distances[reference] & distances[index]).values()) < required_pairs:
                continue

            match = align(positioned[reference], rotations[index])
            if match is not None:
                beacons, position = match
                positioned[index] = beacons
                positions.append(position)
                remaining.remove(index)
                queue.append(index)

    if remaining:
        message = "Scanner reports cannot be connected by twelve-beacon overlaps"
        raise ValueError(message)

    return set().union(*positioned.values()), positions


def main() -> None:
    """Main entry point.

    Reuse scanner alignment and find the greatest Manhattan distance between scanners.
    """
    _, positions = map_scanners(sys.stdin.read())
    print(
        max(
            (sum(abs(a - b) for a, b in zip(left, right, strict=True)) for left, right in combinations(positions, 2)),
            default=0,
        )
    )


if __name__ == "__main__":
    main()
