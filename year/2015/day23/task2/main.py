# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 23, Task 2.

URL: https://adventofcode.com/2015/day/23
Author: Jose A. Romero
"""

import re
import sys


def run_program(program: list[tuple[str, str, str | None]], initial_a: int) -> int:
    """Execute the two-register assembly program and return register ``b``."""
    registers = {"a": initial_a, "b": 0}
    pointer = 0
    while 0 <= pointer < len(program):
        instruction, first, second = program[pointer]
        offset = 1
        if instruction == "hlf":
            registers[first] //= 2
        elif instruction == "tpl":
            registers[first] *= 3
        elif instruction == "inc":
            registers[first] += 1
        elif instruction == "jmp":
            offset = int(first)
        elif (instruction == "jie" and registers[first] % 2 == 0) or (instruction == "jio" and registers[first] == 1):
            offset = int(second)
        pointer += offset
    return registers["b"]


def main() -> None:
    """Main entry point.

    Run the assembly program with register ``a`` initially set to one.
    """
    program = []
    for line in sys.stdin:
        instruction, *operands = re.findall(r"[a-z]+|[+-]?\d+", line)
        program.append((instruction, operands[0], operands[1] if len(operands) > 1 else None))
    print(run_program(program, 1))


if __name__ == "__main__":
    main()
