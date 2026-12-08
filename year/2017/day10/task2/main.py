# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 10, Task 2.

URL: https://adventofcode.com/2017/day/10
Author: Jose A. Romero
"""

import sys
from functools import reduce
from operator import xor


def main() -> None:
    """Main entry point.

    Reads input from standard input, performs the knot hash algorithm on an array of length 5 or
    256 depending on the input, and prints the resulting dense hash as a hexadecimal string.
    """
    array_len_in_sample = 5

    lengths = [ord(x) for x in sys.stdin.read().strip()] + [17, 31, 73, 47, 23]
    array_len = 5 if len(lengths) < array_len_in_sample else 256

    cur_pos = 0
    array = list(range(array_len))
    for k in range(64):
        for skip, length in enumerate(lengths, start=k * len(lengths)):
            new_array = array.copy()
            for i in range(length):
                new_array[(cur_pos + i) % array_len] = array[(cur_pos + length - 1 - i) % array_len]

            array = new_array
            cur_pos = (cur_pos + length + skip) % array_len

    print("".join(f"{reduce(xor, array[i : i + 16]):02x}" for i in range(0, 256, 16)))


if __name__ == "__main__":
    main()
