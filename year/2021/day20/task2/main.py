# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 20, Task 2.

URL: https://adventofcode.com/2021/day/20
Author: Jose A. Romero
"""

import sys

ALGORITHM_SIZE = 1 << 9


def enhanced_count(text: str, steps: int) -> int:
    """Enhance a growing image window while tracking its infinite background.

    Args:
        text: The enhancement lookup followed by the initial image.
        steps: The number of simultaneous enhancement rounds.

    Returns:
        The number of lit pixels after all rounds.

    Raises:
        ValueError: If the resulting image contains infinitely many lit pixels.
    """
    lookup, image = text.strip().split("\n\n", 1)
    algorithm = [tile == "#" for tile in "".join(lookup.split())]
    assert len(algorithm) == ALGORITHM_SIZE
    pixels = [[tile == "#" for tile in row] for row in image.splitlines()]
    background = False
    for _ in range(steps):
        height, width = len(pixels), len(pixels[0])
        border = [background] * (width + 4)
        padded = [border, border, *([background] * 2 + row + [background] * 2 for row in pixels), border, border]
        windows = [[(row[c] << 2) | (row[c + 1] << 1) | row[c + 2] for c in range(width + 2)] for row in padded]
        pixels = [
            [
                algorithm[(top << 6) | (middle << 3) | bottom]
                for top, middle, bottom in zip(windows[r], windows[r + 1], windows[r + 2], strict=True)
            ]
            for r in range(height + 2)
        ]
        background = algorithm[-1 if background else 0]

    if background:
        message = "The enhanced image contains infinitely many lit pixels"
        raise ValueError(message)

    return sum(map(sum, pixels))


def main() -> None:
    """Main entry point.

    Extend the same infinite-background enhancement to fifty rounds.
    """
    print(enhanced_count(sys.stdin.read(), 50))


if __name__ == "__main__":
    main()
