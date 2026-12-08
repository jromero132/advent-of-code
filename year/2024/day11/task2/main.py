# Copyright (c) 2024 - Jose A. Romero (jromero132)

"""Advent of Code 2024 - Day 11, Task 2.

URL: https://adventofcode.com/2024/day/11
Author: Jose A. Romero
"""

import sys


def get_stones_at_blink(stone_id: str, blink: int, memo: dict[tuple[int, int], int]) -> int:
    """Count descendants of a stone after the remaining blinks.

    Args:
        stone_id: The stone's decimal label.
        blink: The number of transformations remaining.
        memo: Cached counts keyed by stone label and remaining blinks.

    Returns:
        The number of stones produced.
    """
    if (stone_id, blink) not in memo:
        if blink == 0:
            stones = 1

        elif stone_id == "0":
            stones = get_stones_at_blink("1", blink - 1, memo)

        elif len(stone_id) % 2 == 0:
            mid = len(stone_id) // 2
            stones = get_stones_at_blink(stone_id[:mid], blink - 1, memo)
            stones += get_stones_at_blink(str(int(stone_id[mid:])), blink - 1, memo)

        else:
            stones = get_stones_at_blink(str(int(stone_id) * 2024), blink - 1, memo)

        memo[(stone_id, blink)] = stones

    return memo[(stone_id, blink)]


def main() -> None:
    """Main entry point.

    Use memoization to count stones after the extended blinking period.
    """
    total_blinks = 75
    stones = sys.stdin.read().strip().split()
    memo = {}
    print(sum(get_stones_at_blink(s, total_blinks, memo) for s in stones))


if __name__ == "__main__":
    main()
