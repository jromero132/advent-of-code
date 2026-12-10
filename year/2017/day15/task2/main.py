# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 15, Task 2.

URL: https://adventofcode.com/2017/day/15
Author: Jose A. Romero
"""

import re
import sys

FACTOR_A = 16807
FACTOR_B = 48271
MODULUS = 2147483647
LOWER_MASK = 65535


def main() -> None:
    """Main entry point.

    Compare pairs from generators filtered by their required divisibility rules.
    """
    seeds = [int(value) for value in re.findall(r"\d+", sys.stdin.read())]
    seed_a, seed_b = seeds
    pair_count = 5_000_000
    matches = 0
    for _ in range(pair_count):
        while True:
            seed_a = seed_a * FACTOR_A % MODULUS
            if seed_a % 4 == 0:
                break
        while True:
            seed_b = seed_b * FACTOR_B % MODULUS
            if seed_b % 8 == 0:
                break
        matches += (seed_a & LOWER_MASK) == (seed_b & LOWER_MASK)
    print(matches)


if __name__ == "__main__":
    main()
