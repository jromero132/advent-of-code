# Copyright (c) 2017 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 7, Task 1.

URL: https://adventofcode.com/2017/day/7
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reads a sequence of program definitions from standard input and prints the name of the bottom
    program.
    """
    num_of_program_ops = 2

    bottom, above = set(), set()
    for line in sys.stdin:
        program_def = line.strip().split(" -> ")
        program = program_def[0]
        programs_above = program_def[1] if len(program_def) == num_of_program_ops else ""
        bottom.add(program.split()[0])
        for p in programs_above.split(", "):
            above.add(p)

    print((bottom - above).pop())


if __name__ == "__main__":
    main()
