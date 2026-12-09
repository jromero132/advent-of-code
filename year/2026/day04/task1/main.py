# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 4, Task 1.

URL: https://adventofcode.com/2026/day/4
Author: Jose A. Romero
"""

import sys


def get_shortest_sequence_len(sequence: str) -> int:
    """Calculate the length of the shortest sequence based on specific rules.

    Args:
        sequence (str): The input sequence to analyze.

    Returns:
        int: The length of the shortest sequence.
    """
    for length in range(1, len(sequence)):
        pattern = list(sequence[:length])
        for idx in range(length, len(sequence), length):
            equal = True
            for i in range(min(length, len(sequence) - idx)):
                if sequence[idx + i] == "?":
                    continue

                if sequence[idx + i] != pattern[i]:
                    if pattern[i] == "?":
                        pattern[i] = sequence[idx + i]
                        continue

                    equal = False
                    break

            if not equal:
                break

        else:
            return length

    return len(sequence)


def main() -> None:
    """Main entry point.

    Find each wildcard sequence's shortest consistent repeating period and sum the lengths.
    """
    ans = 0
    for line in sys.stdin:
        stripped_line = line.rstrip(" \n")
        ans += get_shortest_sequence_len(stripped_line)

    print(ans)


if __name__ == "__main__":
    main()
