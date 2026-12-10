# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 24, Task 2.

URL: https://adventofcode.com/2018/day/24
Author: Jose A. Romero
"""

import re
import sys


def main() -> None:  # noqa: C901, PLR0912
    """Main entry point.

    Find the least immune-system attack boost that wins combat.
    """
    text = sys.stdin.read()
    boost = 0
    while True:
        groups = []
        army = ""
        for line in text.splitlines():
            if line.endswith(":"):
                army = line[:-1]
            elif line:
                numbers = list(map(int, re.findall(r"\d+", line)))
                details = re.search(r"\((.*?)\)", line)
                weak = set()
                immune = set()
                if details:
                    for clause in details.group(1).split("; "):
                        target = weak if clause.startswith("weak to ") else immune
                        target.update(clause.split(" to ")[1].split(", "))
                groups.append(
                    {
                        "army": army,
                        "units": numbers[0],
                        "hp": numbers[1],
                        "damage": numbers[-2] + (boost if army == "Immune System" else 0),
                        "attack": re.search(r"does \d+ (\w+) damage", line).group(1),
                        "initiative": numbers[-1],
                        "weak": weak,
                        "immune": immune,
                    }
                )

        def power(group: dict) -> int:
            return group["units"] * group["damage"]

        def potential(attacker: dict, defender: dict) -> int:
            if attacker["attack"] in defender["immune"]:
                return 0
            return power(attacker) * (2 if attacker["attack"] in defender["weak"] else 1)

        while True:
            armies = {group["army"] for group in groups if group["units"]}
            if len(armies) <= 1:
                winner = next(iter(armies)) if armies else None
                if winner == "Immune System":
                    print(sum(group["units"] for group in groups))
                    return
                break
            targets = {}
            selected = set()
            for attacker in sorted(
                (group for group in groups if group["units"]),
                key=lambda group: (power(group), group["initiative"]),
                reverse=True,
            ):
                options = [
                    group
                    for group in groups
                    if group["units"] and group["army"] != attacker["army"] and id(group) not in selected
                ]
                if options:
                    target = max(
                        options, key=lambda group: (potential(attacker, group), power(group), group["initiative"])
                    )
                    if potential(attacker, target):
                        targets[id(attacker)] = target
                        selected.add(id(target))
            losses = 0
            for attacker in sorted(groups, key=lambda group: group["initiative"], reverse=True):
                target = targets.get(id(attacker))
                if attacker["units"] and target and target["units"]:
                    killed = min(target["units"], potential(attacker, target) // target["hp"])
                    target["units"] -= killed
                    losses += killed
            groups = [group for group in groups if group["units"]]
            if losses == 0:
                break
        boost += 1


if __name__ == "__main__":
    main()
