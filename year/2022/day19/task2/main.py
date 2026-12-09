# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2022 - Day 19, Task 2.

URL: https://adventofcode.com/2022/day/19
Author: Jose A. Romero
"""

import re
import sys
from math import prod

Resources = tuple[int, int, int]
Blueprint = tuple[int, list[Resources]]
GEODE_ROBOT = 3


def parse_blueprints(text: str) -> list[Blueprint]:
    """Parse robot costs from single-line or wrapped blueprints.

    Keep the blueprint identifier and the ore, clay, and obsidian cost of each robot.

    Args:
        text: The blueprint descriptions.

    Returns:
        Blueprint identifiers and costs in ore, clay, obsidian, and geode robot order.
    """
    values = list(map(int, re.findall(r"\d+", text)))
    blueprints = []
    for offset in range(0, len(values), 7):
        identifier, ore, clay, obs_ore, obs_clay, geo_ore, geo_obs = values[offset : offset + 7]
        blueprints.append((identifier, [(ore, 0, 0), (clay, 0, 0), (obs_ore, obs_clay, 0), (geo_ore, 0, geo_obs)]))
    return blueprints


def max_geodes(costs: list[Resources], minutes: int) -> int:
    """Find the most geodes obtainable from one blueprint.

    Jump to the earliest time each next robot can be built. Cap surplus resources and
    production, discard dominated states, and prune using an optimistic geode bound.

    Args:
        costs: The resource costs in ore, clay, obsidian, and geode robot order.
        minutes: The available production time.

    Returns:
        The maximum number of geodes opened.
    """
    limits = tuple(max(cost[axis] for cost in costs) for axis in range(3))
    stack = [(minutes, (0, 0, 0), (1, 0, 0), 0)]
    seen: dict[tuple[int, Resources, Resources], int] = {}
    best = 0
    while stack:
        time, stock, robots, geodes = stack.pop()
        best = max(best, geodes)
        if geodes + time * (time - 1) // 2 <= best:
            continue

        capped = tuple(min(stock[i], max(0, limits[i] * time - robots[i] * (time - 1))) for i in range(3))
        stock = capped[0], capped[1], capped[2]
        key = time, stock, robots
        if seen.get(key, -1) >= geodes:
            continue

        seen[key] = geodes
        for kind, cost in enumerate(costs):
            if kind != GEODE_ROBOT and robots[kind] >= limits[kind]:
                continue

            wait = 0
            for axis, required in enumerate(cost):
                missing = required - stock[axis]
                if missing > 0:
                    if robots[axis] == 0:
                        break
                    wait = max(wait, (missing + robots[axis] - 1) // robots[axis])

            else:
                remaining = time - wait - 1
                if remaining > 0:
                    resources = tuple(stock[i] + robots[i] * (wait + 1) - cost[i] for i in range(3))
                    production = tuple(robots[i] + (kind == i) for i in range(3))
                    stack.append(
                        (
                            remaining,
                            (resources[0], resources[1], resources[2]),
                            (production[0], production[1], production[2]),
                            geodes + (remaining if kind == GEODE_ROBOT else 0),
                        )
                    )
    return best


def main() -> None:
    """Main entry point.

    Multiply the first three blueprints' maximum geode counts after thirty-two minutes.
    """
    blueprints = parse_blueprints(sys.stdin.read())
    print(prod(max_geodes(costs, 32) for _, costs in blueprints[:3]))


if __name__ == "__main__":
    main()
