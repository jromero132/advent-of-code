# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 14, Task 2.

URL: https://adventofcode.com/2020/day/14
Author: Jose A. Romero
"""

import re
import sys
from collections import Counter

Cube = tuple[int, int]


def parse_program(text: str) -> list[tuple[str, int, int]]:
    """Associate each memory write with its active mask.

    Args:
        text: The initialization instructions.

    Returns:
        The mask, address and value for every ordered write.
    """
    writes = []
    mask = ""
    for line in text.splitlines():
        if line.startswith("mask"):
            mask = line.split(" = ")[1]

        elif line.strip():
            address, value = map(int, re.findall(r"\d+", line))
            writes.append((mask, address, value))

    return writes


def intersect(left: Cube, right: Cube) -> Cube | None:
    """Intersect address cubes represented by their fixed positions and fixed values.

    Args:
        left: The first fixed-bit mask and values.
        right: The second fixed-bit mask and values.

    Returns:
        The shared cube, or no intersection when fixed bits disagree.
    """
    mask_a, bits_a = left
    mask_b, bits_b = right
    if (bits_a ^ bits_b) & mask_a & mask_b:
        return None
    return mask_a | mask_b, bits_a | bits_b


def initialize(text: str, *, floating: bool = False) -> int:
    """Execute masked writes, using symbolic address cubes for floating-bit decoding.

    Args:
        text: The initialization program.
        floating: Whether the mask changes addresses instead of values.

    Returns:
        The sum of the values remaining in memory.
    """
    writes = parse_program(text)
    if not floating:
        memory = {}
        for mask, address, value in writes:
            memory[address] = (value & int(mask.replace("X", "1"), 2)) | int(mask.replace("X", "0"), 2)

        return sum(memory.values())

    width = max((max(len(mask), address.bit_length()) for mask, address, _ in writes), default=0)
    all_bits = (1 << width) - 1
    covered = Counter()
    total = 0
    for mask, address, value in reversed(writes):
        fixed = all_bits ^ int("".join("1" if bit == "X" else "0" for bit in mask), 2)
        cube = fixed, (address | int(mask.replace("X", "0"), 2)) & fixed
        uncovered = 1 << (width - fixed.bit_count())
        changes = Counter()
        for previous, coefficient in covered.items():
            overlap = intersect(previous, cube)
            if overlap is not None:
                uncovered -= coefficient * (1 << (width - overlap[0].bit_count()))
                changes[overlap] -= coefficient

        total += value * uncovered
        changes[cube] += 1
        covered.update(changes)
        covered = Counter({previous: coefficient for previous, coefficient in covered.items() if coefficient})

    return total


def main() -> None:
    """Main entry point.

    Decode floating addresses symbolically without enumerating exponentially many cells.
    """
    print(initialize(sys.stdin.read(), floating=True))


if __name__ == "__main__":
    main()
