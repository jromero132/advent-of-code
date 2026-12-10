# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 14, Task 1.

URL: https://adventofcode.com/2016/day/14
Author: Jose A. Romero
"""

import hashlib
import re
import sys
from collections import Counter

PART_TWO = False
KEY_COUNT = 64


def find_key(salt: str, *, stretched: bool = False) -> int:
    """Find the index of the 64th key using a rolling thousand-hash window."""
    cache: dict[int, str] = {}

    def digest(index: int) -> str:
        """Return the salted MD5 digest, with optional key stretching."""
        if index not in cache:
            value = hashlib.md5(f"{salt}{index}".encode()).hexdigest()
            if stretched:
                for _ in range(2016):
                    value = hashlib.md5(value.encode()).hexdigest()
            cache[index] = value
        return cache[index]

    quintuplets: dict[int, set[str]] = {}

    def quints(index: int) -> set[str]:
        """Return all characters repeated five times in this digest."""
        if index not in quintuplets:
            quintuplets[index] = {match.group(1) for match in re.finditer(r"(.)\1{4}", digest(index))}
        return quintuplets[index]

    future = Counter(character for index in range(1, 1001) for character in quints(index))
    key_count = 0
    index = 0
    while True:
        triplet = re.search(r"(.)\1{2}", digest(index))
        if triplet and future[triplet.group(1)]:
            key_count += 1
            if key_count == KEY_COUNT:
                return index
        future.subtract(quints(index + 1))
        future.update(quints(index + 1001))
        index += 1


def main() -> None:
    """Main entry point.

    Read a salt and print the index of its 64th one-time-pad key.
    """
    print(find_key(sys.stdin.read().strip(), stretched=PART_TWO))


if __name__ == "__main__":
    main()
