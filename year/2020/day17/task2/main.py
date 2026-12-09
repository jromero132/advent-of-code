# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 17, Task 2.

URL: https://adventofcode.com/2020/day/17
Author: Jose A. Romero
"""

import sys
from collections import Counter
from itertools import product

BIRTH_NEIGHBORS = 3


def boot(text: str, dimensions: int, cycles: int = 6) -> int:
    """Run sparse Conway cycles in the requested number of dimensions.

    Args:
        text: The initial two-dimensional active slice.
        dimensions: The number of coordinates per cube.
        cycles: The number of simultaneous update rounds.

    Returns:
        The number of active cubes after the boot sequence.
    """
    active = {
        (r, c, *((0,) * (dimensions - 2)))
        for r, row in enumerate(text.splitlines())
        for c, tile in enumerate(row)
        if tile == "#"
    }
    offsets = [offset for offset in product((-1, 0, 1), repeat=dimensions) if any(offset)]
    for _ in range(cycles):
        counts = Counter(
            tuple(value + shift for value, shift in zip(point, offset, strict=True))
            for point in active
            for offset in offsets
        )
        active = {
            point
            for point, count in counts.items()
            if count == BIRTH_NEIGHBORS or (count == BIRTH_NEIGHBORS - 1 and point in active)
        }
    return len(active)


def main() -> None:
    """Main entry point.

    Extend the same sparse neighbor-count simulation to four dimensions.
    """
    print(boot(sys.stdin.read(), 4))


if __name__ == "__main__":
    main()
