# Copyright (c) 2015 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 5, Task 1.

URL: https://adventofcode.com/2015/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Compute the number of strings that are considered "nice" based on the given rules.
    """
    min_vowels = 3
    invalid_substr = ["ab", "cd", "pq", "xy"]
    ans = 0
    for line in sys.stdin:
        if all(substr not in line for substr in invalid_substr) and sum(line.count(c) for c in "aeiou") >= min_vowels:
            for i in range(1, len(line)):
                if line[i] == line[i - 1]:
                    ans += 1
                    break

    print(ans)


if __name__ == "__main__":
    main()
