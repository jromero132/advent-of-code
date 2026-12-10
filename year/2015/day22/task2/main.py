# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2015 - Day 22, Task 2.

URL: https://adventofcode.com/2015/day/22
Author: Jose A. Romero
"""

import heapq
import re
import sys

SPELLS = ((53, "missile"), (73, "drain"), (113, "shield"), (173, "poison"), (229, "recharge"))
SMALL_BOSS_HP = 20
SAMPLE_PLAYER_HP = 10
SAMPLE_PLAYER_MANA = 250
PLAYER_HP = 50
PLAYER_MANA = 500
SHIELD_ARMOR = 7
POISON_DAMAGE = 3
RECHARGE_MANA = 101
DRAIN_DAMAGE = 2
DRAIN_HEAL = 2
MISSILE_DAMAGE = 4
SHIELD_DURATION = 6
POISON_DURATION = 6
RECHARGE_DURATION = 5


def apply_effects(state: tuple[int, ...]) -> tuple[tuple[int, ...], int]:
    """Apply active effects and return the updated state and armor."""
    hp, mana, boss_hp, shield, poison, recharge = state
    armor = SHIELD_ARMOR if shield else 0
    boss_hp -= POISON_DAMAGE if poison else 0
    mana += RECHARGE_MANA if recharge else 0
    return (
        (hp, mana, boss_hp, max(0, shield - 1), max(0, poison - 1), max(0, recharge - 1)),
        armor,
    )


def can_cast(spell: str, cost: int, state: tuple[int, ...]) -> bool:
    """Return whether a spell can be cast with the available mana and timers."""
    if state[1] < cost:
        return False
    if spell == "shield" and state[3]:
        return False
    if spell == "poison" and state[4]:
        return False
    return not (spell == "recharge" and state[5])


def cast_spell(state: tuple[int, ...], spell: str, cost: int) -> tuple[int, ...]:
    """Cast one spell and return the resulting combat state."""
    hp, mana, boss_hp, shield, poison, recharge = state
    mana -= cost
    if spell == "missile":
        boss_hp -= MISSILE_DAMAGE
    elif spell == "drain":
        boss_hp -= DRAIN_DAMAGE
        hp += DRAIN_HEAL
    elif spell == "shield":
        shield = SHIELD_DURATION
    elif spell == "poison":
        poison = POISON_DURATION
    else:
        recharge = RECHARGE_DURATION
    return hp, mana, boss_hp, shield, poison, recharge


def boss_turn(state: tuple[int, ...], boss_damage: int, armor: int) -> tuple[int, ...] | None:
    """Resolve the boss attack, returning ``None`` if the player is defeated."""
    hp, mana, boss_hp, shield, poison, recharge = state
    hp -= max(1, boss_damage - armor)
    if hp <= 0:
        return None
    return hp, mana, boss_hp, shield, poison, recharge


def least_mana(boss_hp: int, boss_damage: int, *, hard: bool = True) -> int:
    """Use Dijkstra's algorithm to find the least mana spent to win."""
    player_hp, player_mana = (
        (SAMPLE_PLAYER_HP, SAMPLE_PLAYER_MANA) if boss_hp <= SMALL_BOSS_HP else (PLAYER_HP, PLAYER_MANA)
    )
    initial_state = (player_hp, player_mana, boss_hp, 0, 0, 0)
    queue = [(0, *initial_state, True)]
    best = {}
    while queue:
        spent, hp, mana, enemy_hp, shield, poison, recharge, player_turn = heapq.heappop(queue)
        state = (hp, mana, enemy_hp, shield, poison, recharge)
        state_key = (*state, player_turn)
        if spent >= best.get(state_key, float("inf")):
            continue
        best[state_key] = spent
        if player_turn and hard:
            hp -= 1
            if hp <= 0:
                continue
            state = (hp, mana, enemy_hp, shield, poison, recharge)
        state, armor = apply_effects(state)
        if state[2] <= 0:
            return spent
        if player_turn:
            for cost, spell in SPELLS:
                if can_cast(spell, cost, state):
                    next_state = cast_spell(state, spell, cost)
                    heapq.heappush(queue, (spent + cost, *next_state, False))
        else:
            next_state = boss_turn(state, boss_damage, armor)
            if next_state is not None:
                heapq.heappush(queue, (spent, *next_state, True))
    raise ValueError


def main() -> None:
    """Main entry point.

    Find the least mana needed to win on hard mode.
    """
    boss_hp, boss_damage = map(int, re.findall(r"\d+", sys.stdin.read()))
    print(least_mana(boss_hp, boss_damage))


if __name__ == "__main__":
    main()
