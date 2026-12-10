# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 21, Task 1.

URL: https://adventofcode.com/2016/day/21
Author: Jose A. Romero
"""

import sys
from functools import reduce

PART_TWO = False
SAMPLE_INSTRUCTION_COUNT = 8
BASED_ROTATE_THRESHOLD = 4


def apply(password: str, instruction: str) -> str:
    """Apply one password-scrambling instruction."""
    words = instruction.split()
    letters = list(password)
    if words[0] == "swap" and words[1] == "position":
        first, second = int(words[2]), int(words[5])
        letters[first], letters[second] = letters[second], letters[first]
    elif words[0] == "swap":
        first, second = letters.index(words[2]), letters.index(words[5])
        letters[first], letters[second] = letters[second], letters[first]
    elif words[0] == "rotate" and words[1] == "based":
        index = letters.index(words[-1])
        amount = 1 + index + (index >= BASED_ROTATE_THRESHOLD)
        amount %= len(letters)
        letters = letters[-amount:] + letters[:-amount] if amount else letters
    elif words[0] == "rotate":
        amount = int(words[2]) % len(letters)
        if words[1] == "left":
            amount = -amount
        letters = letters[-amount:] + letters[:-amount] if amount else letters
    elif words[0] == "reverse":
        first, second = int(words[2]), int(words[4])
        letters[first : second + 1] = reversed(letters[first : second + 1])
    else:
        first, second = int(words[2]), int(words[5])
        letter = letters.pop(first)
        letters.insert(second, letter)
    return "".join(letters)


def unscramble(password: str, instructions: list[str]) -> str:
    """Invert instructions while retaining all valid inverse position rotations."""
    candidates = {password}
    for instruction in reversed(instructions):
        words = instruction.split()
        if words[0] == "rotate" and words[1] == "based":
            previous = set()
            for candidate in candidates:
                for shift in range(len(candidate)):
                    possible = candidate[shift:] + candidate[:shift]
                    if apply(possible, instruction) == candidate:
                        previous.add(possible)
            candidates = previous
        else:
            inverse = instruction
            if words[0] == "rotate" and words[1] in ("left", "right"):
                inverse = f"rotate {'right' if words[1] == 'left' else 'left'} {words[2]} steps"
            elif words[0] == "move":
                inverse = f"move position {words[5]} to position {words[2]}"
            candidates = {apply(candidate, inverse) for candidate in candidates}
    if not candidates:
        raise ValueError
    return min(candidates)


def main() -> None:
    """Main entry point.

    Apply the provided scrambling steps to the puzzle password and print the result.
    """
    instructions = [line.strip() for line in sys.stdin if line.strip()]
    password = (
        ("decab" if len(instructions) == SAMPLE_INSTRUCTION_COUNT else "fbgdceah")
        if PART_TWO
        else ("abcde" if len(instructions) == SAMPLE_INSTRUCTION_COUNT else "abcdefgh")
    )
    print(unscramble(password, instructions) if PART_TWO else reduce(apply, instructions, password))


if __name__ == "__main__":
    main()
