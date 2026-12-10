# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 19, Task 1.

URL: https://adventofcode.com/2018/day/19
Author: Jose A. Romero
"""

import sys


def execute(text: str, initial: int = 0) -> int:
    """Run a bound-instruction-pointer device program.

    Args:
        text: Program text with an instruction-pointer binding.
        initial: Initial value for register zero.

    Returns:
        Final value of register zero.
    """
    lines = text.splitlines()
    ip_register = int(lines[0].split()[1])
    program = [(line.split()[0], *map(int, line.split()[1:])) for line in lines[1:]]
    operations = {
        "addr": lambda r, a, b: r[a] + r[b],
        "addi": lambda r, a, b: r[a] + b,
        "mulr": lambda r, a, b: r[a] * r[b],
        "muli": lambda r, a, b: r[a] * b,
        "banr": lambda r, a, b: r[a] & r[b],
        "bani": lambda r, a, b: r[a] & b,
        "borr": lambda r, a, b: r[a] | r[b],
        "bori": lambda r, a, b: r[a] | b,
        "setr": lambda r, a, _b: r[a],
        "seti": lambda _r, a, _b: a,
        "gtir": lambda r, a, b: int(a > r[b]),
        "gtri": lambda r, a, b: int(r[a] > b),
        "gtrr": lambda r, a, b: int(r[a] > r[b]),
        "eqir": lambda r, a, b: int(a == r[b]),
        "eqri": lambda r, a, b: int(r[a] == b),
        "eqrr": lambda r, a, b: int(r[a] == r[b]),
    }
    registers = [initial, 0, 0, 0, 0, 0]
    ip = 0
    while 0 <= ip < len(program):
        registers[ip_register] = ip
        name, a, b, c = program[ip]
        registers[c] = operations[name](registers, a, b)
        ip = registers[ip_register] + 1
    return registers[0]


def main() -> None:
    """Main entry point.

    Print register zero after the program halts.
    """
    print(execute(sys.stdin.read()))


if __name__ == "__main__":
    main()
