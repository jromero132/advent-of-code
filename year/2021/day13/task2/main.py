# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 13, Task 2.

URL: https://adventofcode.com/2021/day/13
Author: Jose A. Romero
"""

import sys

Point = tuple[int, int]
MAX_SAMPLE_DOTS = 18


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


def render(dots: set[Point], *, empty: str = ".") -> str:
    """Render the folded code with hashes and the selected empty-cell character.

    Args:
        dots: The final marked coordinates.
        empty: The character for unmarked cells, defaulting to dots for sample comparisons.

    Returns:
        The complete multiline image, without empty trailing rows or columns.
    """
    if not dots:
        return ""

    xs, ys = zip(*dots, strict=True)
    columns = range(min(0, *xs), max(xs) + 1)
    rows = range(min(0, *ys), max(ys) + 1)
    return "\n".join("".join("#" if (x, y) in dots else empty for x in columns) for y in rows)


def main() -> None:
    """Main entry point.

    Apply every fold, using dots for small samples and spaces for larger puzzle inputs.
    """
    dots, folds = parse_paper(sys.stdin.read())
    empty = "." if len(dots) <= MAX_SAMPLE_DOTS else " "
    for axis, crease in folds:
        dots = fold(dots, axis, crease)

    print(render(dots, empty=empty))


if __name__ == "__main__":
    main()
