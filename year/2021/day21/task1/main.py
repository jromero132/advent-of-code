# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 21, Task 1.

URL: https://adventofcode.com/2021/day/21
Author: Jose A. Romero
"""

import sys


def deterministic_game(positions: list[int], goal: int = 1000) -> int:
    """Simulate alternating turns with a deterministic one-hundred-sided die.

    Args:
        positions: The two initial board positions.
        goal: The winning score.

    Returns:
        The losing score multiplied by the number of rolls.
    """
    positions = positions.copy()
    scores = [0, 0]
    rolls, player = 0, 0
    while max(scores) < goal:
        movement = sum((rolls + i) % 100 + 1 for i in range(3))
        rolls += 3
        positions[player] = (positions[player] + movement - 1) % 10 + 1
        scores[player] += positions[player]
        player = 1 - player
    return min(scores) * rolls


def main() -> None:
    """Main entry point.

    Play the deterministic dice game and report the losing score times rolls.
    """
    positions = [int(line.rsplit(":", 1)[1]) for line in sys.stdin if line.strip()]
    print(deterministic_game(positions))


if __name__ == "__main__":
    main()
