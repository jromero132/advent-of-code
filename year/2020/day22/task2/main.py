# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2020 - Day 22, Task 2.

URL: https://adventofcode.com/2020/day/22
Author: Jose A. Romero
"""

import sys
from collections import deque
from functools import cache
from itertools import islice


def combat(first: tuple[int, ...], second: tuple[int, ...], *, recursive: bool = False) -> tuple[int, tuple[int, ...]]:
    """Play Combat, optionally applying recursive subgames and repeated-state protection.

    Args:
        first: Player one's cards from top to bottom.
        second: Player two's cards from top to bottom.
        recursive: Whether to enable Recursive Combat.

    Returns:
        The winning player number and that player's remaining deck.
    """

    @cache
    def subgame(deck1: tuple[int, ...], deck2: tuple[int, ...]) -> int:
        """Cache subgame winners without retaining their final decks."""
        return play(deck1, deck2)[0]

    def play(deck1: tuple[int, ...], deck2: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
        """Run one game with its own history of paired deck configurations."""
        left, right = deque(deck1), deque(deck2)
        seen = set()
        while left and right:
            if recursive:
                state = tuple(left), tuple(right)

                if state in seen:
                    return 1, tuple(left)

                seen.add(state)

            card1, card2 = left.popleft(), right.popleft()

            if recursive and len(left) >= card1 and len(right) >= card2:
                winner = subgame(tuple(islice(left, card1)), tuple(islice(right, card2)))

            else:
                winner = 1 if card1 > card2 else 2

            if winner == 1:
                left.extend((card1, card2))

            else:
                right.extend((card2, card1))

        return (1, tuple(left)) if left else (2, tuple(right))

    return play(first, second)


def score(text: str, *, recursive: bool = False) -> int:
    """Parse two decks, play the game and score the winning deck.

    Args:
        text: The two labeled player decks.
        recursive: Whether to use Recursive Combat.

    Returns:
        The bottom-up weighted sum of the winning cards.
    """
    first, second = (tuple(map(int, block.splitlines()[1:])) for block in text.strip().split("\n\n"))
    _, winner = combat(first, second, recursive=recursive)
    return sum(weight * card for weight, card in enumerate(reversed(winner), 1))


def main() -> None:
    """Main entry point.

    Extend Combat with recursive subgames and per-game repeated-state protection.
    """
    print(score(sys.stdin.read(), recursive=True))


if __name__ == "__main__":
    main()
