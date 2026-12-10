# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 12, Task 1.

URL: https://adventofcode.com/2016/day/12
Author: Jose A. Romero
"""

import sys

PART_TWO = False


def run(program: list[list[str]], initial_c: int = 0) -> int:
    """Execute an assembunny program and return register ``a``."""
    registers = {"a": 0, "b": 0, "c": initial_c, "d": 0}
    pointer = 0

    def value(token: str) -> int:
        """Resolve an integer literal or register name."""
        return registers[token] if token in registers else int(token)

    while 0 <= pointer < len(program):
        operation, first, *rest = program[pointer]
        if operation == "cpy":
            if rest and rest[0] in registers:
                registers[rest[0]] = value(first)
            pointer += 1
        elif operation == "inc":
            if first in registers:
                registers[first] += 1
            pointer += 1
        elif operation == "dec":
            if first in registers:
                registers[first] -= 1
            pointer += 1
        elif value(first) != 0:
            pointer += value(rest[0])
        else:
            pointer += 1
    return registers["a"]


def main() -> None:
    """Main entry point.

    Execute the supplied assembunny instructions with all registers initialized to zero.
    """
    program = [line.split() for line in sys.stdin if line.strip()]
    print(run(program, 1 if PART_TWO else 0))


if __name__ == "__main__":
    main()
