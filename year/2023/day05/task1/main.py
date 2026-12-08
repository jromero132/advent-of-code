# Copyright (c) 2023 - Jose A. Romero (jromero132)

"""Advent of Code 2023 - Day 5, Task 1.

URL: https://adventofcode.com/2023/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Apply each mapping stage to the seed values and print the lowest location.
    """
    input_parts = sys.stdin.read().strip().split("\n\n")
    seeds = [int(n) for n in input_parts[0].split()[1:]]
    maps = [[[int(num) for num in section.split()] for section in map_.split("\n")[1:]] for map_ in input_parts[1:]]

    for map_ in maps:
        checked = [False] * len(seeds)
        for sector in map_:
            for i in range(len(seeds)):
                if not checked[i] and sector[1] <= seeds[i] < sector[1] + sector[2]:
                    seeds[i] = sector[0] + seeds[i] - sector[1]
                    checked[i] = True

    print(min(seeds))


if __name__ == "__main__":
    main()
