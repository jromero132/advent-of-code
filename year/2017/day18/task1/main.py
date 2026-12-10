# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 18, Task 1.

URL: https://adventofcode.com/2017/day/18
Author: Jose A. Romero
"""

import sys


def value(token: str, registers: dict[str, int]) -> int:
    """Resolve an instruction operand as an integer or register value."""
    try:
        return int(token)
    except ValueError:
        return registers.get(token, 0)


def recover_frequency(program: list[list[str]]) -> int:
    """Execute the sound program until a nonzero receive recovers a sound."""
    registers: dict[str, int] = {}
    sounds: list[int] = []
    pointer = 0
    while 0 <= pointer < len(program):
        instruction = program[pointer]
        operation, target = instruction[:2]
        if operation == "snd":
            sounds.append(value(target, registers))
        elif operation == "set":
            registers[target] = value(instruction[2], registers)
        elif operation == "add":
            registers[target] = registers.get(target, 0) + value(instruction[2], registers)
        elif operation == "mul":
            registers[target] = registers.get(target, 0) * value(instruction[2], registers)
        elif operation == "mod":
            registers[target] = registers.get(target, 0) % value(instruction[2], registers)
        elif operation == "rcv" and value(target, registers):
            return sounds[-1]
        elif operation == "jgz" and value(target, registers) > 0:
            pointer += value(instruction[2], registers)
            continue
        pointer += 1
    raise ValueError


def main() -> None:
    """Main entry point.

    Print the most recently played sound recovered by the duet program.
    """
    program = [line.split() for line in sys.stdin.read().splitlines() if line.strip()]
    print(recover_frequency(program))


if __name__ == "__main__":
    main()
