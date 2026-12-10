# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 23, Task 1.

URL: https://adventofcode.com/2017/day/23
Author: Jose A. Romero
"""

import sys


def value(token: str, registers: dict[str, int]) -> int:
    """Resolve an instruction operand as an integer or register value."""
    try:
        return int(token)
    except ValueError:
        return registers.get(token, 0)


def main() -> None:
    """Main entry point.

    Execute the coprocessor program and print how many multiplication instructions run.
    """
    program = [line.split() for line in sys.stdin.read().splitlines() if line.strip()]
    registers: dict[str, int] = {}
    pointer = multiplications = 0
    while 0 <= pointer < len(program):
        operation, target, operand = program[pointer]
        if operation == "set":
            registers[target] = value(operand, registers)
        elif operation == "sub":
            registers[target] = registers.get(target, 0) - value(operand, registers)
        elif operation == "mul":
            registers[target] = registers.get(target, 0) * value(operand, registers)
            multiplications += 1
        elif value(target, registers) != 0:
            pointer += value(operand, registers)
            continue
        pointer += 1
    print(multiplications)


if __name__ == "__main__":
    main()
