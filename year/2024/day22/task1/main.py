# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 22, Task 1.

URL: https://adventofcode.com/2024/day/22
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Evolve each buyer's secret number and sum the final values.
    """
    universe = (1 << 24) - 1  # used for pruning; to calculate modulo 16777216
    ans = 0
    for line in sys.stdin:
        secret_number = int(line.strip())
        for _ in range(2000):
            # multiply by 64 and prune
            secret_number = (secret_number ^ (secret_number << 6)) & universe
            # divide by 32 and prune
            secret_number = (secret_number ^ (secret_number >> 5)) & universe
            # multiply by 2048 and prune
            secret_number = (secret_number ^ (secret_number << 11)) & universe

        ans += secret_number
    print(ans)


if __name__ == "__main__":
    main()
