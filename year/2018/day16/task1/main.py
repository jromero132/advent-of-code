# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 16, Task 1.

URL: https://adventofcode.com/2018/day/16
Author: Jose A. Romero
"""

import re
import sys

OPS = {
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
THREE_OR_MORE = 3


def main() -> None:
    """Main entry point.

    Count samples matching at least three operations.
    """
    text = sys.stdin.read()
    before_after = re.findall(r"Before:\s*\[([^\]]+)\]\s*\n(\d+ \d+ \d+ \d+)\s*\nAfter:\s*\[([^\]]+)\]", text)
    count = 0
    for before, instruction, after in before_after:
        registers = [int(value) for value in before.split(",")]
        _, a, b, c = map(int, instruction.split())
        expected = [int(value) for value in after.split(",")]
        matches = 0
        for operation in OPS.values():
            result = registers.copy()
            result[c] = operation(registers, a, b)
            matches += result == expected
        count += matches >= THREE_OR_MORE
    print(count)


if __name__ == "__main__":
    main()
