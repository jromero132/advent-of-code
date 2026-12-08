# Copyright (c) 2020 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 8, Task 1.

URL: https://adventofcode.com/2020/day/8
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Run the boot program until an instruction repeats and print the accumulator.
    """
    operations = [line.strip().split() for line in sys.stdin]
    checked = [False] * len(operations)
    accumulator, i = 0, 0
    while i < len(operations) and not checked[i]:
        checked[i] = True
        op, arg = operations[i]
        match op:
            case "nop":
                i += 1

            case "acc":
                accumulator += int(arg)
                i += 1

            case "jmp":
                i += int(arg)

    print(accumulator)


if __name__ == "__main__":
    main()
