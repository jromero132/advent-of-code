# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 10, Task 1.

URL: https://adventofcode.com/2017/day/10
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a comma-separated list of lengths from standard input, performs the knot hash algorithm
    on an array of length 5 or 256 depending on the input, and prints the product of the first two
    elements.
    """
    array_len_in_sample = 5

    lengths = [int(x) for x in sys.stdin.read().strip().split(",")]
    array_len = 5 if len(lengths) < array_len_in_sample else 256

    cur_pos, skip = 0, 0
    array = list(range(array_len))
    for skip, length in enumerate(lengths):
        new_array = array.copy()
        for i in range(length):
            new_array[(cur_pos + i) % array_len] = array[(cur_pos + length - 1 - i) % array_len]

        array = new_array
        cur_pos = (cur_pos + length + skip) % array_len

    print(array[0] * array[1])


if __name__ == "__main__":
    main()
