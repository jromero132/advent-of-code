# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 8, Task 1.

URL: https://adventofcode.com/2019/day/8
Author: Jose A. Romero
"""

import sys

MAX_SAMPLE_PIXELS = 20


def main() -> None:
    """Main entry point.

    Find the image layer with the fewest zeroes and print its checksum.
    """
    picture = sys.stdin.read().strip()
    wide, tall = (3, 2) if len(picture) <= MAX_SAMPLE_PIXELS else (25, 6)
    layer_size = wide * tall
    layers = len(picture) // layer_size

    ans, min_zeros = 0, layer_size
    for layer in range(layers):
        zeros, ones, twos = 0, 0, 0
        for c in picture[layer * layer_size : (layer + 1) * layer_size]:
            zeros += c == "0"
            ones += c == "1"
            twos += c == "2"

        if zeros < min_zeros:
            min_zeros = zeros
            ans = ones * twos

    print(ans)


if __name__ == "__main__":
    main()
