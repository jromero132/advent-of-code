# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 24, Task 1.

URL: https://adventofcode.com/2018/day/24
Author: Jose A. Romero
"""

import re
import sys


def parse_armies(text: str) -> list[dict]:
    """Parse both armies into mutable group records.

    Args:
        text: Group descriptions.

    Returns:
        Groups with combat statistics and army labels.
    """
    groups = []
    army = ""
    for line in text.splitlines():
        if line.endswith(":"):
            army = line[:-1]
        elif line:
            numbers = list(map(int, re.findall(r"\d+", line)))
            units, hit_points = numbers[:2]
            damage, initiative = numbers[-2:]
            attack_type = re.search(r"does \d+ (\w+) damage", line).group(1)
            weaknesses = set()
            immunities = set()
            details = re.search(r"\((.*?)\)", line)
            if details:
                for clause in details.group(1).split("; "):
                    target = weaknesses if clause.startswith("weak to ") else immunities
                    target.update(clause.split(" to ")[1].split(", "))
            groups.append(
                {
                    "army": army,
                    "units": units,
                    "hp": hit_points,
                    "damage": damage,
                    "attack": attack_type,
                    "initiative": initiative,
                    "weak": weaknesses,
                    "immune": immunities,
                }
            )
    return groups


def fight(text: str, boost: int = 0) -> tuple[str | None, int]:  # noqa: C901
    """Simulate combat until an army wins or combat stalemates.

    Args:
        text: Group descriptions.
        boost: Extra attack damage for immune-system units.

    Returns:
        Winning army or None, and total surviving units.
    """
    groups = parse_armies(text)
    for group in groups:
        if group["army"] == "Immune System":
            group["damage"] += boost

    def effective_power(group: dict) -> int:
        return group["units"] * group["damage"]

    def damage(attacker: dict, defender: dict) -> int:
        if attacker["attack"] in defender["immune"]:
            return 0
        multiplier = 2 if attacker["attack"] in defender["weak"] else 1
        return effective_power(attacker) * multiplier

    while True:
        armies = {group["army"] for group in groups if group["units"]}
        if len(armies) <= 1:
            return (next(iter(armies)) if armies else None), sum(group["units"] for group in groups)
        choices = {}
        targeted = set()
        for attacker in sorted(
            (group for group in groups if group["units"]),
            key=lambda group: (effective_power(group), group["initiative"]),
            reverse=True,
        ):
            enemies = [
                group
                for group in groups
                if group["units"] and group["army"] != attacker["army"] and id(group) not in targeted
            ]
            if enemies:
                target = max(
                    enemies,
                    key=lambda group: (damage(attacker, group), effective_power(group), group["initiative"]),
                )
                if damage(attacker, target):
                    choices[id(attacker)] = target
                    targeted.add(id(target))
        killed = 0
        for attacker in sorted(groups, key=lambda group: group["initiative"], reverse=True):
            target = choices.get(id(attacker))
            if attacker["units"] and target and target["units"]:
                losses = min(target["units"], damage(attacker, target) // target["hp"])
                target["units"] -= losses
                killed += losses
        groups = [group for group in groups if group["units"]]
        if killed == 0:
            return None, sum(group["units"] for group in groups)


def main() -> None:
    """Main entry point.

    Print the winning army's remaining unit count.
    """
    print(fight(sys.stdin.read())[1])


if __name__ == "__main__":
    main()
