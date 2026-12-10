# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 16, Task 2.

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
OPCODE_COUNT = 16


def main() -> None:
    """Main entry point.

    Deduce opcode numbers and execute the test program.
    """
    text = sys.stdin.read()
    samples = re.findall(r"Before:\s*\[([^\]]+)\]\s*\n(\d+ \d+ \d+ \d+)\s*\nAfter:\s*\[([^\]]+)\]", text)
    candidates = {number: set(OPS) for number in range(OPCODE_COUNT)}
    for before, instruction, after in samples:
        registers = [int(value) for value in before.split(",")]
        opcode, a, b, c = map(int, instruction.split())
        expected = [int(value) for value in after.split(",")]
        matches = set()
        for name, operation in OPS.items():
            result = registers.copy()
            result[c] = operation(registers, a, b)
            if result == expected:
                matches.add(name)
        candidates[opcode] &= matches
    mapping = {}
    while len(mapping) < OPCODE_COUNT:
        singles = {
            code: next(iter(names)) for code, names in candidates.items() if code not in mapping and len(names) == 1
        }
        if not singles:
            break
        for code, name in singles.items():
            mapping[code] = name
            for other, names in candidates.items():
                if other != code:
                    names.discard(name)
    program = [
        tuple(map(int, line.split()))
        for line in text.split("\n\n")[-1].splitlines()
        if re.fullmatch(r"\d+ \d+ \d+ \d+", line)
    ]
    registers = [0, 0, 0, 0]
    for opcode, a, b, c in program:
        registers[c] = OPS[mapping[opcode]](registers, a, b)
    print(registers[0])


if __name__ == "__main__":
    main()
