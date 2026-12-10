# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 16, Task 1.

URL: https://adventofcode.com/2016/day/16
Author: Jose A. Romero
"""

import sys

PART_TWO = False
SAMPLE_SEED_MAX_LENGTH = 5


def checksum(seed: str, disk_size: int) -> str:
    """Build the dragon data and reduce it to its odd-length checksum."""
    data = bytearray(int(bit) for bit in seed)
    while len(data) < disk_size:
        original_length = len(data)
        data.append(0)
        data.extend(1 - data[index] for index in range(original_length - 1, -1, -1))
    data = data[:disk_size]
    block_size = disk_size & -disk_size
    if block_size == 1:
        return "".join(str(bit) for bit in data)
    return "".join(str(1 - sum(data[start : start + block_size]) % 2) for start in range(0, disk_size, block_size))


def main() -> None:
    """Main entry point.

    Read the initial state and calculate the checksum for the selected disk.
    """
    seed = sys.stdin.read().strip()
    sample_seed = len(seed) <= SAMPLE_SEED_MAX_LENGTH
    disk_size = (20 if sample_seed else 35_651_584) if PART_TWO else (20 if sample_seed else 272)
    print(checksum(seed, disk_size))


if __name__ == "__main__":
    main()
