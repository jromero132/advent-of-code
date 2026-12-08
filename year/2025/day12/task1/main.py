# Copyright (c) 2025 - Jose A. Romero (jromero132)

"""Advent of Code 2025 - Day 12, Task 1.

URL: https://adventofcode.com/2025/day/12
Author: Jose A. Romero
"""

import sys
from functools import cache

Shape = tuple[tuple[int, int], ...]


def orientations(shape: Shape) -> set[Shape]:
    """Return all distinct rotations and reflections, normalized to the origin."""
    result = set()
    for reflect in (False, True):
        points = [(x, -y if reflect else y) for x, y in shape]
        for _ in range(4):
            min_x = min(x for x, _ in points)
            min_y = min(y for _, y in points)
            result.add(tuple(sorted((x - min_x, y - min_y) for x, y in points)))
            points = [(-y, x) for x, y in points]
    return result


def placements(shape: Shape, width: int, height: int) -> set[int]:
    """Represent every placement of a shape as a bit mask of occupied cells."""
    masks = set()
    for rotated in orientations(shape):
        shape_width = max(x for x, _ in rotated) + 1
        shape_height = max(y for _, y in rotated) + 1
        for dx in range(width - shape_width + 1):
            for dy in range(height - shape_height + 1):
                masks.add(sum(1 << ((y + dy) * width + x + dx) for x, y in rotated))
    return masks


def can_fit(width: int, height: int, shapes: list[Shape], counts: tuple[int, ...]) -> bool:
    """Decide whether the requested shapes fit without overlapping.

    Quickly reject regions with too little area and accept those with enough independent
    bounding-box slots. Search only regions where those two checks are inconclusive.
    """
    if sum(len(shape) * count for shape, count in zip(shapes, counts, strict=True)) > width * height:
        return False
    max_width = max(max(x for x, _ in shape) + 1 for shape in shapes)
    max_height = max(max(y for _, y in shape) + 1 for shape in shapes)
    if (width // max_width) * (height // max_height) >= sum(counts):
        return True

    masks = [placements(shape, width, height) for shape in shapes]

    @cache
    def search(occupied: int, remaining: tuple[int, ...]) -> bool:
        """Place the most constrained remaining shape without overlapping."""
        if not any(remaining):
            return True
        candidates = []
        for index, count in enumerate(remaining):
            if count:
                available = [mask for mask in masks[index] if not mask & occupied]
                if len(available) < count:
                    return False
                candidates.append((len(available), index, available))
        _, index, available = min(candidates)
        next_remaining = list(remaining)
        next_remaining[index] -= 1
        return any(search(occupied | mask, tuple(next_remaining)) for mask in available)

    return search(0, counts)


def main() -> None:
    """Main entry point.

    Count regions where the requested presents can be packed.
    """
    sections = sys.stdin.read().strip().split("\n\n")
    grids = sections.pop()
    sections.sort(key=lambda section: int(section.splitlines()[0].removesuffix(":")))
    shapes = [
        tuple((x, y) for y, line in enumerate(section.splitlines()[1:]) for x, char in enumerate(line) if char == "#")
        for section in sections
    ]
    ans = 0
    for row in grids.splitlines():
        size, freq = row.split(": ")
        width, length = map(int, size.split("x"))
        ans += can_fit(width, length, shapes, tuple(map(int, freq.split())))
    print(ans)


if __name__ == "__main__":
    main()
