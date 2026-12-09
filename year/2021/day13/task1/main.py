# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 13, Task 1.

URL: https://adventofcode.com/2021/day/13
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int]


def parse_paper(text: str) -> tuple[set[Point], list[tuple[str, int]]]:
    """Parse dot coordinates and fold instructions.

    Args:
        text: The marked paper and its instructions.

    Returns:
        The unique dots and ordered folds.
    """
    dots = set()
    folds = []
    for line in text.splitlines():
        if line.startswith("fold along "):
            axis, value = line.removeprefix("fold along ").split("=")
            folds.append((axis, int(value)))

        elif line.strip():
            x, y = map(int, line.split(","))
            dots.add((x, y))

    return dots, folds


def fold(dots: set[Point], axis: str, crease: int) -> set[Point]:
    """Reflect dots beyond a crease, merging overlaps.

    Args:
        dots: The current dot coordinates.
        axis: The coordinate perpendicular to the fold.
        crease: The fold coordinate.

    Returns:
        The unique dots on the folded paper.
    """
    if axis == "x":
        return {(min(x, 2 * crease - x), y) for x, y in dots if x != crease}

    return {(x, min(y, 2 * crease - y)) for x, y in dots if y != crease}


def main() -> None:
    """Main entry point.

    Apply the first fold and count the remaining dots.
    """
    dots, folds = parse_paper(sys.stdin.read())
    if folds:
        dots = fold(dots, *folds[0])

    print(len(dots))


if __name__ == "__main__":
    main()
