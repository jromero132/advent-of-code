# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 5, Task 2.

URL: https://adventofcode.com/2024/day/5
Author: Jose A. Romero
"""

import sys


def main() -> None:
    """Main entry point.

    Reorder invalid updates and sum their corrected middle pages.
    """
    rules, updates = sys.stdin.read().split("\n\n")
    rules = {tuple(line.split("|")) for line in rules.split()}
    updates = [line.split(",") for line in updates.split()]

    ans = 0
    for update in updates:
        valid = True
        for i in range(len(update)):
            for j in range(i + 1, len(update)):
                if (update[j], update[i]) in rules:
                    valid = False
                    update[i], update[j] = update[j], update[i]

        if not valid:
            ans += int(update[len(update) // 2])

    print(ans)


if __name__ == "__main__":
    main()
