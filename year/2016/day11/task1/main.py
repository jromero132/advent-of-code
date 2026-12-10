# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 11, Task 1.

URL: https://adventofcode.com/2016/day/11
Author: Jose A. Romero
"""

import re
import sys
from heapq import heappop, heappush

PART_TWO = False
LAST_FLOOR = 3


def safe(pairs: tuple[tuple[int, int], ...]) -> bool:
    """Return whether no unpaired microchip is exposed to another generator."""
    generators = {generator for generator, _ in pairs}
    return all(generator == chip or chip not in generators for generator, chip in pairs)


def safe_load(load: tuple[tuple[int, int], ...]) -> bool:
    """Return whether the elevator load can safely stop between floors."""
    generators = {pair for pair, component in load if component == 0}
    chips = {pair for pair, component in load if component == 1}
    return not generators or chips <= generators


def next_states(state: tuple[tuple[int, int], ...], elevator: int) -> list[tuple[int, tuple[tuple[int, int], ...]]]:
    """Generate legal one-floor elevator moves from the current arrangement."""
    items = [
        (pair_index, component)
        for pair_index, pair in enumerate(state)
        for component, floor in enumerate(pair)
        if floor == elevator
    ]
    loads = [(item,) for item in items]
    loads.extend(
        (items[first], items[second]) for first in range(len(items)) for second in range(first + 1, len(items))
    )
    result = []
    for direction in (1, -1):
        destination = elevator + direction
        if not 0 <= destination <= LAST_FLOOR:
            continue
        for load in loads:
            if not safe_load(load):
                continue
            moved = [list(pair) for pair in state]
            for pair_index, component in load:
                moved[pair_index][component] = destination
            canonical = tuple(sorted(tuple(pair) for pair in moved))
            if safe(canonical):
                result.append((destination, canonical))
    return result


def minimum_steps(text: str, extra_pairs: int = 0) -> int:
    """Find the shortest elevator route with canonicalized-pair A* search."""
    floors: dict[str, list[int]] = {}
    for floor, line in enumerate(text.splitlines()):
        for element in re.findall(r"(\w+)(?:-compatible)? microchip", line):
            floors.setdefault(element, [0, 0])[1] = floor
        for element in re.findall(r"(\w+) generator", line):
            floors.setdefault(element, [0, 0])[0] = floor
    pairs = [tuple(floors[name]) for name in sorted(floors)]
    pairs.extend([(0, 0)] * extra_pairs)
    start = (0, tuple(sorted(pairs)))
    remaining = sum(LAST_FLOOR - floor for pair in start[1] for floor in pair)
    queue = [(steps_lower_bound(remaining), 0, start)]
    best = {start: 0}
    while queue:
        _, steps, (elevator, state) = heappop(queue)
        if steps != best[(elevator, state)]:
            continue
        if all(generator == LAST_FLOOR and chip == LAST_FLOOR for generator, chip in state):
            return steps
        for next_state in next_states(state, elevator):
            next_steps = steps + 1
            if next_steps < best.get(next_state, 1 << 60):
                best[next_state] = next_steps
                remaining = sum(LAST_FLOOR - floor for pair in next_state[1] for floor in pair)
                estimate = next_steps + steps_lower_bound(remaining)
                heappush(queue, (estimate, next_steps, next_state))
    raise ValueError


def steps_lower_bound(remaining_distance: int) -> int:
    """Bound remaining moves by how many items the elevator can carry upward."""
    return (remaining_distance + 1) // 2


def main() -> None:
    """Main entry point.

    Read the floor descriptions and print the fewest elevator moves needed.
    """
    print(minimum_steps(sys.stdin.read(), 2 if PART_TWO else 0))


if __name__ == "__main__":
    main()
