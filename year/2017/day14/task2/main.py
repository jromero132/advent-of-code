# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 14, Task 2.

URL: https://adventofcode.com/2017/day/14
Author: Jose A. Romero
"""

import sys

SUFFIX = (17, 31, 73, 47, 23)
SIZE = 256
GRID_SIZE = 128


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


def count_regions(key: str) -> int:
    """Build the used-square grid and count its four-direction connected regions."""
    grid = [
        [(int(knot_hash(f"{key}-{row}"), 16) >> (GRID_SIZE - 1 - column)) & 1 for column in range(GRID_SIZE)]
        for row in range(GRID_SIZE)
    ]
    regions = 0
    for row in range(GRID_SIZE):
        for column in range(GRID_SIZE):
            if not grid[row][column]:
                continue
            regions += 1
            grid[row][column] = 0
            pending = [(row, column)]
            while pending:
                current_row, current_column = pending.pop()
                for next_row, next_column in (
                    (current_row - 1, current_column),
                    (current_row + 1, current_column),
                    (current_row, current_column - 1),
                    (current_row, current_column + 1),
                ):
                    if 0 <= next_row < GRID_SIZE and 0 <= next_column < GRID_SIZE and grid[next_row][next_column]:
                        grid[next_row][next_column] = 0
                        pending.append((next_row, next_column))
    return regions


def main() -> None:
    """Main entry point.

    Print the number of connected regions of used squares on the disk.
    """
    print(count_regions(sys.stdin.read().strip()))


if __name__ == "__main__":
    main()
