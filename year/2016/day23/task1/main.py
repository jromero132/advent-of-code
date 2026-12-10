# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 23, Task 1.

URL: https://adventofcode.com/2016/day/23
Author: Jose A. Romero
"""

import sys

PART_TWO = False
OPERAND_COUNT = 2
REGISTER_COUNT = 3
MULTIPLY_LOOP_SIZE = 6


def resolve(token: str, registers: dict[str, int]) -> int:
    """Resolve an integer literal or register name."""
    return registers[token] if token in registers else int(token)


def multiply_loop(code: list[list[str]], pointer: int, registers: dict[str, int]) -> int | None:
    """Collapse a canonical positive nested add loop, if its operands are independent."""
    if pointer + MULTIPLY_LOOP_SIZE > len(code):
        return None
    first, second, third, fourth, fifth, sixth = code[pointer : pointer + MULTIPLY_LOOP_SIZE]
    if (
        first[0] != "cpy"
        or second[0] != "inc"
        or third != ["dec", first[2]]
        or fourth != ["jnz", first[2], "-2"]
        or fifth[0] != "dec"
        or sixth != ["jnz", fifth[1], "-5"]
    ):
        return None
    source, counter, accumulator, outer = first[1], first[2], second[1], fifth[1]
    if (
        not all(name in registers for name in (counter, accumulator, outer))
        or len({counter, accumulator, outer}) != REGISTER_COUNT
        or source in {counter, accumulator, outer}
    ):
        return None
    multiplier = resolve(source, registers)
    if multiplier <= 0 or registers[outer] <= 0:
        return None
    registers[accumulator] += multiplier * registers[outer]
    registers[counter] = 0
    registers[outer] = 0
    return pointer + MULTIPLY_LOOP_SIZE


def execute(code: list[list[str]], pointer: int, registers: dict[str, int]) -> int:
    """Execute one assembunny instruction and return the next instruction pointer."""
    operation, first, *rest = code[pointer]
    if operation == "cpy":
        if rest and rest[0] in registers:
            registers[rest[0]] = resolve(first, registers)
        return pointer + 1
    if operation == "inc":
        if first in registers:
            registers[first] += 1
        return pointer + 1
    if operation == "dec":
        if first in registers:
            registers[first] -= 1
        return pointer + 1
    if operation == "jnz":
        return pointer + resolve(rest[0], registers) if resolve(first, registers) else pointer + 1
    if operation == "tgl":
        toggle(code, pointer + resolve(first, registers))
        return pointer + 1
    return pointer + 1


def toggle(code: list[list[str]], target: int) -> None:
    """Toggle the instruction at ``target`` when it is within the program."""
    if 0 <= target < len(code):
        instruction = code[target]
        if len(instruction) == OPERAND_COUNT:
            instruction[0] = "dec" if instruction[0] == "inc" else "inc"
        else:
            instruction[0] = "cpy" if instruction[0] == "jnz" else "jnz"


def run(program: list[list[str]], initial_a: int) -> int:
    """Run self-modifying assembunny with safe add and multiplication shortcuts."""
    code = [line[:] for line in program]
    registers = {"a": initial_a, "b": 0, "c": 0, "d": 0}
    pointer = 0
    while 0 <= pointer < len(code):
        optimized_pointer = multiply_loop(code, pointer, registers)
        pointer = optimized_pointer if optimized_pointer is not None else execute(code, pointer, registers)
    return registers["a"]


def main() -> None:
    """Main entry point.

    Execute the toggling program with the initial value assigned to register ``a``.
    """
    program = [line.split() for line in sys.stdin if line.strip()]
    initial_a = 12 if PART_TWO else 7
    print(run(program, initial_a))


if __name__ == "__main__":
    main()
