# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 8, Task 2.

URL: https://adventofcode.com/2019/day/8
Author: Jose A. Romero
"""

import sys

MAX_SAMPLE_PIXELS = 20


def main() -> None:
    """Main entry point.

    Composite the image layers and display the decoded pixels.
    """
    picture = sys.stdin.read().strip()
    wide, tall = (2, 2) if len(picture) <= MAX_SAMPLE_PIXELS else (25, 6)
    layer_size = wide * tall
    layers = len(picture) // layer_size
    image = []
    for i in range(tall):
        image.append([])
        for j in range(wide):
            image[-1].append(
                next(
                    pixel
                    for pixel in (picture[layer * layer_size + i * wide + j] for layer in range(layers))
                    if pixel != "2"
                ),
            )
    for row in image:
        for pixel in row:
            print("█" if pixel == "0" else "░", end="")
        print()
    # The decoded puzzle message is GZKJY.


if __name__ == "__main__":
    main()
