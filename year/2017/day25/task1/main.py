# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2017 - Day 25, Task 1.

URL: https://adventofcode.com/2017/day/25
Author: Jose A. Romero
"""

import re
import sys


def parse_blueprint(
    text: str,
) -> tuple[str, int, dict[str, dict[int, tuple[int, int, str]]]]:
    """Parse the initial state, checksum step count, and state transition table."""
    start = re.search(r"Begin in state ([A-Z])", text)
    steps = re.search(r"after (\d+) steps", text)
    if start is None or steps is None:
        raise ValueError
    blocks = re.split(r"(?m)^In state ([A-Z]):\s*$", text)
    transitions: dict[str, dict[int, tuple[int, int, str]]] = {}
    for state, body in zip(blocks[1::2], blocks[2::2], strict=True):
        branches = re.split(r"If the current value is ([01]):", body)
        state_rules = {}
        for value_text, branch in zip(branches[1::2], branches[2::2], strict=True):
            write = re.search(r"Write the value ([01])", branch)
            move = re.search(r"Move one slot to the (left|right)", branch)
            next_state = re.search(r"Continue with state ([A-Z])", branch)
            if write is None or move is None or next_state is None:
                raise ValueError
            state_rules[int(value_text)] = (
                int(write.group(1)),
                -1 if move.group(1) == "left" else 1,
                next_state.group(1),
            )
        transitions[state] = state_rules
    return start.group(1), int(steps.group(1)), transitions


def checksum(text: str) -> int:
    """Simulate the blueprint and return the number of ones on the tape."""
    state, steps, transitions = parse_blueprint(text)
    tape: set[int] = set()
    position = 0
    for _ in range(steps):
        current = int(position in tape)
        written, movement, state = transitions[state][current]
        if written:
            tape.add(position)
        else:
            tape.discard(position)
        position += movement
    return len(tape)


def main() -> None:
    """Main entry point.

    Run the described Turing machine and print its diagnostic checksum.
    """
    print(checksum(sys.stdin.read()))


if __name__ == "__main__":
    main()
