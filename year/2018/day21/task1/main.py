# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 21, Task 1.

URL: https://adventofcode.com/2018/day/21
Author: Jose A. Romero
"""

import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator


def observed_values(text: str) -> Iterator[int]:
    """Yield the value compared with register zero at the halt-test instruction.

    Args:
        text: Bound-IP device program.

    Yields:
        Comparison values as the program runs.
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
    comparison = next(index for index, (name, a, b, _) in enumerate(program) if name == "eqrr" and (a == 0 or b == 0))
    compared_register = program[comparison][2] if program[comparison][1] == 0 else program[comparison][1]
    registers = [0] * 6
    ip = 0
    while 0 <= ip < len(program):
        if ip == comparison:
            yield registers[compared_register]
        registers[ip_register] = ip
        name, a, b, c = program[ip]
        registers[c] = operations[name](registers, a, b)
        ip = registers[ip_register] + 1


def main() -> None:
    """Main entry point.

    Print the first value that can make the program halt.
    """
    print(next(observed_values(sys.stdin.read())))


if __name__ == "__main__":
    main()
