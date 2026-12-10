# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 11, Task 2.

URL: https://adventofcode.com/2015/day/11
Author: Jose A. Romero
"""

import sys

REQUIRED_PAIRS = 2


def is_valid(password: str) -> bool:
    """Return whether a password satisfies all three security requirements."""
    if any(char in password for char in "iol"):
        return False
    if not any(
        ord(password[index + 2]) == ord(password[index]) + 2 and ord(password[index + 1]) == ord(password[index]) + 1
        for index in range(len(password) - 2)
    ):
        return False

    pairs = set()
    index = 0
    while index < len(password) - 1:
        if password[index] == password[index + 1]:
            pairs.add(password[index])
            index += 2
        else:
            index += 1
    return len(pairs) >= REQUIRED_PAIRS


def next_password(password: str) -> str:
    """Return the next valid password lexicographically after ``password``."""
    letters = list(password)
    while True:
        index = len(letters) - 1
        while index >= 0 and letters[index] == "z":
            letters[index] = "a"
            index -= 1
        if index < 0:
            raise ValueError
        letters[index] = chr(ord(letters[index]) + 1)
        if letters[index] in "iol":
            letters[index] = chr(ord(letters[index]) + 1)
            for trailing in range(index + 1, len(letters)):
                letters[trailing] = "a"
        candidate = "".join(letters)
        if is_valid(candidate):
            return candidate


def main() -> None:
    """Main entry point.

    Find the second password that satisfies Santa's password rules.
    """
    print(next_password(next_password(sys.stdin.read().strip())))


if __name__ == "__main__":
    main()
