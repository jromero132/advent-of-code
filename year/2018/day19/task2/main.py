# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 19, Task 2.

URL: https://adventofcode.com/2018/day/19
Author: Jose A. Romero
"""

import sys
from math import isqrt

LOOP_REGISTER_COUNT = 5


def main() -> None:
    """Main entry point.

    Run with register zero initialized to one, accelerating a verified divisor loop.
    """
    lines = sys.stdin.read().splitlines()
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
    divisor_start = None
    divisor_target = None
    for index in range(len(program) - 12):
        block = program[index : index + 13]
        if block[0][0] != "mulr" or block[1][0] != "eqrr":
            continue
        outer, inner, product = block[0][1:]
        first_target, second_target, comparison = block[1][1:]
        if (first_target == product) == (second_target == product):
            continue
        target = second_target if first_target == product else first_target
        comparison_flag = block[6][3]
        if (
            block[0][3] == product
            and len({outer, inner, product, target, ip_register}) == LOOP_REGISTER_COUNT
            and comparison == product
        ):
            matches = block[2] == ("addr", product, ip_register, ip_register) or block[2] == (
                "addr",
                ip_register,
                product,
                ip_register,
            )
            matches = matches and block[3] == ("addi", ip_register, 1, ip_register)
            matches = matches and block[4] in (("addr", 0, outer, 0), ("addr", outer, 0, 0))
            matches = matches and block[5] == ("addi", inner, 1, inner)
            matches = matches and block[6] == ("gtrr", inner, target, comparison_flag)
            matches = matches and block[7] in (
                ("addr", comparison_flag, ip_register, ip_register),
                ("addr", ip_register, comparison_flag, ip_register),
            )
            matches = matches and block[8] == ("seti", index - 1, block[8][2], ip_register)
            matches = matches and block[9] == ("addi", outer, 1, outer)
            matches = matches and block[10] == ("gtrr", outer, target, comparison_flag)
            matches = matches and block[11] in (
                ("addr", comparison_flag, ip_register, ip_register),
                ("addr", ip_register, comparison_flag, ip_register),
            )
            matches = matches and block[12] == ("seti", index - 2, block[12][2], ip_register)
            if matches:
                divisor_start = index
                divisor_target = target
                break
    registers = [1, 0, 0, 0, 0, 0]
    ip = 0
    while 0 <= ip < len(program):
        if ip == divisor_start:
            target = registers[divisor_target]
            registers[0] += sum(
                divisor + (target // divisor if divisor * divisor != target else 0)
                for divisor in range(1, isqrt(target) + 1)
                if target % divisor == 0
            )
            print(registers[0])
            return
        registers[ip_register] = ip
        name, a, b, c = program[ip]
        registers[c] = operations[name](registers, a, b)
        ip = registers[ip_register] + 1
    print(registers[0])


if __name__ == "__main__":
    main()
