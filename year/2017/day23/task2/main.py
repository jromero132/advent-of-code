# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 23, Task 2.

URL: https://adventofcode.com/2017/day/23
Author: Jose A. Romero
"""

import math
import sys

SMALLEST_PRIME = 2


def value(token: str, registers: dict[str, int]) -> int:
    """Resolve an instruction operand as an integer or register value."""
    try:
        return int(token)
    except ValueError:
        return registers.get(token, 0)


def is_canonical(program: list[list[str]]) -> bool:
    """Check that the program exactly matches the known composite-count loop."""
    shape = [
        ("set", "b", None),
        ("set", "c", "b"),
        ("jnz", "a", "2"),
        ("jnz", "1", "5"),
        ("mul", "b", None),
        ("sub", "b", None),
        ("set", "c", "b"),
        ("sub", "c", None),
        ("set", "f", "1"),
        ("set", "d", "2"),
        ("set", "e", "2"),
        ("set", "g", "d"),
        ("mul", "g", "e"),
        ("sub", "g", "b"),
        ("jnz", "g", "2"),
        ("set", "f", "0"),
        ("sub", "e", "-1"),
        ("set", "g", "e"),
        ("sub", "g", "b"),
        ("jnz", "g", "-8"),
        ("sub", "d", "-1"),
        ("set", "g", "d"),
        ("sub", "g", "b"),
        ("jnz", "g", "-13"),
        ("jnz", "f", "2"),
        ("sub", "h", "-1"),
        ("set", "g", "b"),
        ("sub", "g", "c"),
        ("jnz", "g", "2"),
        ("jnz", "1", "3"),
        ("sub", "b", None),
        ("jnz", "1", "-23"),
    ]
    if len(program) != len(shape):
        return False
    for instruction, expected in zip(program, shape, strict=True):
        if len(instruction) != len(expected):
            return False
        if any(wanted is not None and actual != wanted for actual, wanted in zip(instruction, expected, strict=True)):
            return False
    return all(program[index][2].lstrip("-").isdigit() for index in (0, 4, 5, 7, 30))


def is_prime(number: int) -> bool:
    """Return whether a positive integer is prime."""
    if number < SMALLEST_PRIME:
        return False
    if number % 2 == 0:
        return number == SMALLEST_PRIME
    return all(number % divisor for divisor in range(3, math.isqrt(number) + 1, 2))


def optimized_result(program: list[list[str]]) -> int:
    """Count composites in the verified canonical program's inclusive sequence."""
    start = int(program[0][2]) * int(program[4][2]) - int(program[5][2])
    end = start - int(program[7][2])
    step = -int(program[30][2])
    return sum(not is_prime(number) for number in range(start, end + step, step))


def execute(program: list[list[str]]) -> int:
    """Execute a noncanonical program exactly with register a initialized to one."""
    registers = {"a": 1}
    pointer = 0
    while 0 <= pointer < len(program):
        operation, target, operand = program[pointer]
        if operation == "set":
            registers[target] = value(operand, registers)
        elif operation == "sub":
            registers[target] = registers.get(target, 0) - value(operand, registers)
        elif operation == "mul":
            registers[target] = registers.get(target, 0) * value(operand, registers)
        elif value(target, registers) != 0:
            pointer += value(operand, registers)
            continue
        pointer += 1
    return registers.get("h", 0)


def main() -> None:
    """Main entry point.

    Safely optimize only the verified coprocessor loop; otherwise interpret it exactly.
    """
    program = [line.split() for line in sys.stdin.read().splitlines() if line.strip()]
    print(optimized_result(program) if is_canonical(program) else execute(program))


if __name__ == "__main__":
    main()
