# Copyright (c) 2019 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 1, Task 2.

URL: https://adventofcode.com/2019/day/1
Author: Jose A. Romero
"""

import sys

FUEL_MASS_THRESHOLD = 6


def main() -> None:
    """Main entry point.

    Include the fuel needed to carry additional fuel and print the total requirement.
    """
    ans = 0
    for n in sys.stdin:
        module_fuel = int(n)
        while module_fuel > FUEL_MASS_THRESHOLD:
            module_fuel = module_fuel // 3 - 2
            ans += module_fuel
    print(ans)


if __name__ == "__main__":
    main()
