# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 21, Task 2.

URL: https://adventofcode.com/2018/day/21
Author: Jose A. Romero
"""

import sys

BYTE_BASE = 256
IP_REGISTER = 2


def main() -> None:
    """Main entry point.

    Print the last unique halt-test value before the sequence repeats.
    """
    lines = sys.stdin.read().splitlines()
    ip_register = int(lines[0].split()[1])
    program = [(line.split()[0], *map(int, line.split()[1:])) for line in lines[1:]]
    optimized = [
        ("bori", 3, 65536, 4),
        ("seti", 7041048, 8, 3),
        ("bani", 4, 255, 5),
        ("addr", 3, 5, 3),
        ("bani", 3, 16777215, 3),
        ("muli", 3, 65899, 3),
        ("bani", 3, 16777215, 3),
        ("gtir", 256, 4, 5),
        ("addr", 5, 2, 2),
        ("addi", 2, 1, 2),
        ("seti", 27, 6, 2),
        ("seti", 0, 1, 5),
        ("addi", 5, 1, 1),
        ("muli", 1, 256, 1),
        ("gtrr", 1, 4, 1),
        ("addr", 1, 2, 2),
        ("addi", 2, 1, 2),
        ("seti", 25, 1, 2),
        ("addi", 5, 1, 5),
        ("seti", 17, 8, 2),
        ("setr", 5, 2, 4),
        ("seti", 7, 9, 2),
        ("eqrr", 3, 0, 5),
        ("addr", 5, 2, 2),
        ("seti", 5, 3, 2),
    ]
    initialization = [
        ("seti", 123, 0, 3),
        ("bani", 3, 456, 3),
        ("eqri", 3, 72, 3),
        ("addr", 3, 2, 2),
        ("seti", 0, 0, 2),
        ("seti", 0, 6, 3),
    ]
    if ip_register == IP_REGISTER and program[:6] == initialization and program[6:31] == optimized:
        seen_values = set()
        last_value = 0
        value = 0
        while True:
            source = value | 65536
            value = 7041048
            while True:
                value = ((value + (source & 255)) & 16777215) * 65899 & 16777215
                if source < BYTE_BASE:
                    break
                source //= 256
            if value in seen_values:
                print(last_value)
                return
            seen_values.add(value)
            last_value = value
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
    seen = set()
    last = 0
    registers = [0] * 6
    ip = 0
    while 0 <= ip < len(program):
        if ip == comparison:
            value = registers[compared_register]
            if value in seen:
                print(last)
                return
            seen.add(value)
            last = value
        registers[ip_register] = ip
        name, a, b, c = program[ip]
        registers[c] = operations[name](registers, a, b)
        ip = registers[ip_register] + 1
    print(last)


if __name__ == "__main__":
    main()
