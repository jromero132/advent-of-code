# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 19, Task 2.

URL: https://adventofcode.com/2020/day/19
Author: Jose A. Romero
"""

import sys
from functools import cache

Rule = str | tuple[tuple[int, ...], ...]


def matches(rules: dict[int, Rule], message: str) -> bool:
    """Match a complete message by memoizing every possible rule endpoint.

    Args:
        rules: The grammar's terminal strings and alternative rule sequences.
        message: The received message.

    Returns:
        Whether rule zero consumes the entire message.
    """

    @cache
    def endpoints(number: int, position: int) -> frozenset[int]:
        """Find all end positions for a rule starting at the given message position."""
        if position >= len(message):
            return frozenset()

        rule = rules[number]
        if isinstance(rule, str):
            return frozenset({position + len(rule)}) if message.startswith(rule, position) else frozenset()

        ends = set()
        for sequence in rule:
            positions = {position}
            for child in sequence:
                positions = {end for start in positions for end in endpoints(child, start)}
                if not positions:
                    break

            ends.update(positions)

        return frozenset(ends)

    return len(message) in endpoints(0, 0)


def count_matches(text: str, *, recursive: bool = False) -> int:
    """Parse a grammar and count accepted messages, optionally enabling recursive rules.

    Args:
        text: The grammar followed by received messages.
        recursive: Whether to apply the part-two replacements for rules eight and eleven.

    Returns:
        The number of complete matches of rule zero.
    """
    definitions, messages = text.strip().split("\n\n", 1)
    rules = {}
    for line in definitions.splitlines():
        number, body = line.split(": ")
        rules[int(number)] = (
            body.strip('"')
            if '"' in body
            else tuple(tuple(map(int, alternative.split())) for alternative in body.split(" | "))
        )

    if recursive and {8, 11, 42, 31} <= rules.keys():
        rules[8] = ((42,), (42, 8))
        rules[11] = ((42, 31), (42, 11, 31))

    return sum(matches(rules, message) for message in messages.splitlines() if message)


def main() -> None:
    """Main entry point.

    Reuse endpoint matching after enabling the two consuming recursive rules.
    """
    print(count_matches(sys.stdin.read(), recursive=True))


if __name__ == "__main__":
    main()
