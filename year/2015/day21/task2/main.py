# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 21, Task 2.

URL: https://adventofcode.com/2015/day/21
Author: Jose A. Romero
"""

import re
import sys
from itertools import product

WEAPONS = ((8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0))
ARMOR = ((0, 0, 0), (13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5))
RINGS = (
    (0, 0, 0),
    (25, 1, 0),
    (50, 2, 0),
    (100, 3, 0),
    (20, 0, 1),
    (40, 0, 2),
    (80, 0, 3),
)


def losing_costs(boss_hp: int, boss_damage: int, boss_armor: int) -> list[int]:
    """Return all equipment costs for loadouts that lose to the boss."""
    costs = []
    for weapon in WEAPONS:
        for armor in ARMOR:
            for first, second in product(RINGS, repeat=2):
                if first != (0, 0, 0) and first == second:
                    continue
                loadout = (weapon, armor, first, second)
                damage = sum(item[1] for item in loadout)
                defense = sum(item[2] for item in loadout)
                player_rounds = (boss_hp + max(1, damage - boss_armor) - 1) // max(1, damage - boss_armor)
                boss_rounds = (100 + max(1, boss_damage - defense) - 1) // max(1, boss_damage - defense)
                if player_rounds > boss_rounds:
                    costs.append(sum(item[0] for item in loadout))
    return costs


def main() -> None:
    """Main entry point.

    Find the most gold that can be spent while still losing to the boss.
    """
    boss_hp, boss_damage, boss_armor = map(int, re.findall(r"\d+", sys.stdin.read()))
    print(max(losing_costs(boss_hp, boss_damage, boss_armor)))


if __name__ == "__main__":
    main()
