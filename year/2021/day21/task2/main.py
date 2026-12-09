# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 21, Task 2.

URL: https://adventofcode.com/2021/day/21
Author: Jose A. Romero
"""

import sys
from collections import Counter
from functools import cache
from itertools import product

ROLLS = Counter(map(sum, product(range(1, 4), repeat=3)))


def quantum_wins(first: int, second: int, goal: int = 21) -> tuple[int, int]:
    """Count wins in every universe using weighted rolls and cached game states.

    Args:
        first: Player one's initial position.
        second: Player two's initial position.
        goal: The winning score.

    Returns:
        The number of universes won by each player.
    """

    @cache
    def play(p1: int, p2: int, s1: int, s2: int) -> tuple[int, int]:
        """Count wins for the current player and opponent, swapping roles each turn."""
        first_wins, second_wins = 0, 0
        for movement, count in ROLLS.items():
            position = (p1 + movement - 1) % 10 + 1
            score = s1 + position
            if score >= goal:
                first_wins += count

            else:
                other, current = play(p2, position, s2, score)
                first_wins += current * count
                second_wins += other * count

        return first_wins, second_wins

    return play(first, second, 0, 0)


def main() -> None:
    """Main entry point.

    Keep the same board movement and count all quantum outcomes instead of one game.
    """
    positions = [int(line.rsplit(":", 1)[1]) for line in sys.stdin if line.strip()]
    print(max(quantum_wins(*positions)))


if __name__ == "__main__":
    main()
