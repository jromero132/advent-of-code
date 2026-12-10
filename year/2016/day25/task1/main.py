# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 25, Task 1.

URL: https://adventofcode.com/2016/day/25
Author: Jose A. Romero
"""

import sys

ADD_LOOP_SIZE = 3


def resolve(token: str, registers: dict[str, int]) -> int:
    """Resolve an integer literal or register name."""
    return registers[token] if token in registers else int(token)


def execute(program: list[list[str]], pointer: int, registers: dict[str, int]) -> tuple[int, int | None]:
    """Execute an instruction or addition loop, returning the next pointer and optional output."""
    operation, first, *rest = program[pointer]
    if operation == "cpy":
        if rest and rest[0] in registers:
            registers[rest[0]] = resolve(first, registers)
        return pointer + 1, None
    if operation in {"inc", "dec"}:
        if first in registers:
            if operation == "inc" and pointer + ADD_LOOP_SIZE <= len(program) and program[pointer + 1][0] == "dec":
                counter = program[pointer + 1][1]
                if (
                    counter != first
                    and registers.get(counter, 0) > 0
                    and program[pointer + 2] == ["jnz", counter, "-2"]
                ):
                    registers[first] += registers[counter]
                    registers[counter] = 0
                    return pointer + ADD_LOOP_SIZE, None
            registers[first] += 1 if operation == "inc" else -1
        return pointer + 1, None
    if operation == "jnz":
        return (
            pointer + resolve(rest[0], registers) if resolve(first, registers) else pointer + 1,
            None,
        )
    if operation == "out":
        return pointer + 1, resolve(first, registers)
    raise ValueError


def produces_clock(program: list[list[str]], initial_a: int) -> bool:
    """Prove alternating output by finding a repeated state at a backward jump."""
    registers = {"a": initial_a, "b": 0, "c": 0, "d": 0}
    pointer = 0
    expected = 0
    outputs = 0
    seen: dict[tuple[int, int, int, int, int, int], int] = {}
    while 0 <= pointer < len(program):
        previous_pointer = pointer
        pointer, emitted = execute(program, pointer, registers)
        if emitted is not None:
            if emitted != expected:
                return False
            expected ^= 1
            outputs += 1
        # Every cycle must revisit a backward or stationary jump.
        if pointer <= previous_pointer:
            state = (pointer, registers["a"], registers["b"], registers["c"], registers["d"], expected)
            previous_outputs = seen.get(state)
            if previous_outputs is not None:
                return outputs > previous_outputs
            seen[state] = outputs
    return False


def find_clock(program: list[list[str]]) -> int:
    """Find the least positive register ``a`` with a proven alternating cycle."""
    initial_a = 1
    while True:
        if produces_clock(program, initial_a):
            return initial_a
        initial_a += 1


def main() -> None:
    """Main entry point.

    Read the signal-generating assembunny program and print the least valid seed.
    """
    program = [line.split() for line in sys.stdin if line.strip()]
    print(find_clock(program))


if __name__ == "__main__":
    main()
