# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 16, Task 2.

URL: https://adventofcode.com/2021/day/16
Author: Jose A. Romero
"""

import sys
from math import prod

LITERAL = 4
OPERATIONS = {
    0: sum,
    1: prod,
    2: min,
    3: max,
    5: lambda values: int(values[0] > values[1]),
    6: lambda values: int(values[0] < values[1]),
    7: lambda values: int(values[0] == values[1]),
}


def decode(text: str) -> tuple[int, int]:
    """Decode a hexadecimal transmission with recursive packet parsing.

    Args:
        text: The hexadecimal BITS transmission.

    Returns:
        The sum of packet versions and the evaluated outer packet.
    """
    bits = "".join(f"{int(char, 16):04b}" for char in text.strip())
    position = 0

    def read(width: int) -> int:
        """Consume the next fixed-width unsigned integer."""
        nonlocal position
        value = int(bits[position : position + width], 2)
        position += width
        return value

    def packet() -> tuple[int, int]:
        """Read a packet, returning its version sum and evaluated value."""
        versions, kind = read(3), read(3)
        if kind == LITERAL:
            value = 0
            while True:
                more, digit = read(1), read(4)
                value = value * 16 + digit
                if not more:
                    return versions, value

        values = []
        if read(1):
            for _ in range(read(11)):
                child_versions, value = packet()
                versions += child_versions
                values.append(value)

        else:
            length = read(15)
            end = position + length
            while position < end:
                child_versions, value = packet()
                versions += child_versions
                values.append(value)
            assert position == end

        return versions, OPERATIONS[kind](values)

    return packet()


def main() -> None:
    """Main entry point.

    Use the same recursive decoder to evaluate the outermost expression.
    """
    print(decode(sys.stdin.read())[1])


if __name__ == "__main__":
    main()
