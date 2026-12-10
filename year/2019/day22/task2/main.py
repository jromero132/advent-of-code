# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 22, Task 2.

URL: https://adventofcode.com/2019/day/22
Author: Jose A. Romero
"""

import sys

SMALL_DECK = 10007
LARGE_DECK = 119315717514047
REPETITIONS = 101741582076661
Affine = tuple[int, int]


def shuffle(text: str, modulus: int) -> Affine:
    """Combine shuffles into the affine mapping from original card to final position.

    Args:
        text: The ordered shuffle instructions.
        modulus: The deck size.

    Returns:
        The multiplier and offset of the combined position mapping.
    """
    multiplier, offset = 1, 0
    for line in text.splitlines():
        if line == "deal into new stack":
            multiplier, offset = -multiplier, -offset - 1

        elif line.startswith("cut "):
            offset -= int(line.split()[-1])

        elif line.startswith("deal with increment "):
            increment = int(line.split()[-1])
            multiplier, offset = multiplier * increment, offset * increment

        elif line.strip():
            message = f"Unknown shuffle instruction: {line}"
            raise ValueError(message)

        multiplier %= modulus
        offset %= modulus

    return multiplier, offset


def compose(left: Affine, right: Affine, modulus: int) -> Affine:
    """Compose two affine mappings without requiring division.

    Args:
        left: The mapping applied second.
        right: The mapping applied first.
        modulus: The deck size.

    Returns:
        The multiplier and offset of the composition.
    """
    a, b = left
    c, d = right
    return a * c % modulus, (a * d + b) % modulus


def repeat(mapping: Affine, count: int, modulus: int) -> Affine:
    """Exponentiate an affine shuffle by repeated squaring.

    Args:
        mapping: One complete shuffle.
        count: The number of repetitions.
        modulus: The deck size.

    Returns:
        The repeated mapping, including multiplier-one and composite-modulus cases.
    """
    result = 1, 0
    while count:
        if count & 1:
            result = compose(mapping, result, modulus)
        mapping = compose(mapping, mapping, modulus)
        count //= 2
    return result


def main() -> None:
    """Main entry point.

    Exponentiate the same affine shuffle and invert position 2020 in the large deck.
    """
    multiplier, offset = repeat(shuffle(sys.stdin.read(), LARGE_DECK), REPETITIONS, LARGE_DECK)
    print((2020 - offset) * pow(multiplier, -1, LARGE_DECK) % LARGE_DECK)


if __name__ == "__main__":
    main()
