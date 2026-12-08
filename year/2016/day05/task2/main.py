# Copyright (c) 2016 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 5, Task 2.

URL: https://adventofcode.com/2016/day/5
Author: Jose A. Romero
"""

import hashlib
import sys


def main() -> None:
    """Main entry point.

    Compute the password for the given door ID based on the specified hashing rules.
    """
    door_id = sys.stdin.readline().strip()
    prefix = hashlib.md5(door_id.encode())
    password, password_length, index = [""] * 8, 0, 0
    while len(password) != password_length:
        candidate = prefix.copy()
        candidate.update(str(index).encode())
        digest = candidate.digest()
        if digest[0] == 0 and digest[1] == 0 and digest[2] < len(password) and password[digest[2]] == "":
            password[digest[2]] = format(digest[3] >> 4, "x")
            password_length += 1

        index += 1

    print("".join(password))


if __name__ == "__main__":
    main()
