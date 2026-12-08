# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 4, Task 1.

URL: https://adventofcode.com/2015/day/4
Author: Jose A. Romero
"""

import hashlib
import sys


def main() -> None:
    """Main entry point.

    Compute the lowest positive number that, when appended to the secret key, produces an MD5
    hash starting with five zeroes.
    """
    secret_key = sys.stdin.readline().strip()
    n, hashing = 0, ""
    while not hashing.startswith("00000"):
        n += 1
        hashing = hashlib.md5(f"{secret_key}{n}".encode()).hexdigest()

    print(n)


if __name__ == "__main__":
    main()
