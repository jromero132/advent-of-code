# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 14, Task 1.

URL: https://adventofcode.com/2017/day/14
Author: Jose A. Romero
"""

import sys

SUFFIX = (17, 31, 73, 47, 23)
SIZE = 256


def knot_hash(text: str) -> str:
    """Return the 32-character dense knot hash for an ASCII string."""
    lengths = [*text.encode("ascii"), *SUFFIX]
    numbers = bytearray(range(SIZE))
    position = skip = 0
    for _ in range(64):
        for length in lengths:
            end = position + length
            if end <= SIZE:
                numbers[position:end] = numbers[position:end][::-1]
            else:
                wrapped = end - SIZE
                section = numbers[position:] + numbers[:wrapped]
                section.reverse()
                numbers[position:] = section[: SIZE - position]
                numbers[:wrapped] = section[SIZE - position :]
            position = (position + length + skip) % SIZE
            skip += 1
    dense = []
    for start in range(0, SIZE, 16):
        value = 0
        for number in numbers[start : start + 16]:
            value ^= number
        dense.append(value)
    return bytes(dense).hex()


def main() -> None:
    """Main entry point.

    Hash each of the 128 disk rows and print the number of used squares.
    """
    key = sys.stdin.read().strip()
    used = sum(int(knot_hash(f"{key}-{row}"), 16).bit_count() for row in range(128))
    print(used)


if __name__ == "__main__":
    main()
