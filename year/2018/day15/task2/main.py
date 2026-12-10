# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2018 - Day 15, Task 2.

URL: https://adventofcode.com/2018/day/15
Author: Jose A. Romero
"""

import sys

NEIGHBORS = ((0, -1), (-1, 0), (1, 0), (0, 1))


def battle(text: str, elf_power: int) -> tuple[int, str, int]:  # noqa: C901, PLR0912
    """Run a battle, aborting if an elf dies.

    Args:
        text: Cave map.
        elf_power: Attack power for elves.

    Returns:
        Completed rounds, winner, and remaining hit points.
    """
    rows = text.splitlines()
    walls = {(x, y) for y, row in enumerate(rows) for x, tile in enumerate(row) if tile == "#"}
    units = {(x, y): [tile, 200] for y, row in enumerate(rows) for x, tile in enumerate(row) if tile in "EG"}
    rounds = 0
    while True:
        # A dead unit's starting square can be reused before its scheduled turn.
        order = sorted(units.items(), key=lambda item: (item[0][1], item[0][0]))
        for starting_position, unit in order:
            if units.get(starting_position) is not unit:
                continue
            position = starting_position
            kind = unit[0]
            enemies = {point for point, unit in units.items() if unit[0] != kind}
            if not enemies:
                return rounds, kind, sum(unit[1] for unit in units.values())
            occupied = set(units) - {position}
            adjacent = [
                (position[0] + dx, position[1] + dy)
                for dx, dy in NEIGHBORS
                if (position[0] + dx, position[1] + dy) in enemies
            ]
            if not adjacent:
                targets = {
                    (enemy[0] + dx, enemy[1] + dy)
                    for enemy in enemies
                    for dx, dy in NEIGHBORS
                    if (enemy[0] + dx, enemy[1] + dy) not in walls | occupied
                }
                queue = [(position, 0, None)]
                visited = {position}
                reachable = []
                index = 0
                while index < len(queue):
                    current, distance, first_step = queue[index]
                    index += 1
                    if reachable and distance > reachable[0][0]:
                        break
                    if current in targets:
                        reachable.append((distance, current, first_step))
                        continue
                    for dx, dy in NEIGHBORS:
                        next_position = (current[0] + dx, current[1] + dy)
                        if (
                            next_position not in walls
                            and next_position not in occupied
                            and next_position not in visited
                        ):
                            visited.add(next_position)
                            queue.append(
                                (next_position, distance + 1, next_position if first_step is None else first_step)
                            )
                if reachable:
                    _, _, step = min(
                        reachable,
                        key=lambda item: (item[0], item[1][1], item[1][0], item[2][1], item[2][0]),
                    )
                    del units[position]
                    position = step
                    units[position] = unit
                    adjacent = [
                        (position[0] + dx, position[1] + dy)
                        for dx, dy in NEIGHBORS
                        if (position[0] + dx, position[1] + dy) in enemies
                    ]
            if adjacent:
                target = min(adjacent, key=lambda point: (units[point][1], point[1], point[0]))
                units[target][1] -= elf_power if kind == "E" else 3
                if units[target][1] <= 0:
                    dead_kind = units[target][0]
                    del units[target]
                    if dead_kind == "E":
                        return -1, "G", 0
        rounds += 1


def main() -> None:
    """Main entry point.

    Find the least elf attack power that allows the elves to win without losses.
    """
    text = sys.stdin.read()
    power = 4
    while True:
        rounds, winner, hit_points = battle(text, power)
        if winner == "E":
            print(rounds * hit_points)
            return
        power += 1


if __name__ == "__main__":
    main()
