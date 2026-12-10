# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2016 - Day 22, Task 1.

URL: https://adventofcode.com/2016/day/22
Author: Jose A. Romero
"""

import heapq
import re
import sys
from collections import deque

PART_TWO = False
MIN_MERGE_FACTOR = 2


def parse_nodes(text: str) -> dict[tuple[int, int], tuple[int, int]]:
    """Parse node coordinates to their total size and current used space."""
    return {
        (int(x), int(y)): (int(size), int(used))
        for x, y, size, used in re.findall(r"node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T", text)
    }


def viable_pairs(nodes: dict[tuple[int, int], tuple[int, int]]) -> int:
    """Count ordered pairs whose nonempty source fits in the destination."""
    return sum(
        source_used > 0 and source != destination and source_used <= dest_size - dest_used
        for source, (_, source_used) in nodes.items()
        for destination, (dest_size, dest_used) in nodes.items()
    )


def is_reduction_safe(
    nodes: dict[tuple[int, int], tuple[int, int]],
    regular: dict[tuple[int, int], tuple[int, int]],
    walls: set[tuple[int, int]],
) -> bool:
    """Prove that regular data never merges and large nodes never exchange data."""
    payloads = [used for _, used in regular.values() if used]
    if not payloads:
        return False
    min_payload = min(payloads)
    max_payload = max(payloads)
    max_capacity = max(size for size, _ in regular.values())
    return (
        max_payload <= min(size for size, _ in regular.values())
        and MIN_MERGE_FACTOR * min_payload > max_capacity
        and all(nodes[position][1] > max_capacity for position in walls)
        and all(nodes[position][0] - nodes[position][1] < min_payload for position in walls)
    )


def reduced_search(nodes: dict[tuple[int, int], tuple[int, int]]) -> int | None:
    """Use a proved empty-node abstraction when payload sizes cannot mix."""
    min_capacity = min(size for size, _ in nodes.values())
    regular = {position: (size, used) for position, (size, used) in nodes.items() if used < min_capacity}
    if not regular or len(regular) == 1:
        return None
    walls = set(nodes) - set(regular)
    if not is_reduction_safe(nodes, regular, walls):
        return None
    empty = [position for position, (_, used) in regular.items() if not used]
    goal = max(x for x, _ in nodes), min(y for _, y in nodes)
    target = (0, 0)
    if len(empty) != 1 or goal not in regular:
        return None
    start_state = (empty[0], goal)
    queue = [(abs(goal[0]) + abs(goal[1]), 0, start_state)]
    best = {start_state: 0}
    while queue:
        _, steps, (hole, data) = heapq.heappop(queue)
        if steps != best[(hole, data)]:
            continue
        if data == target:
            return steps
        x, y = hole
        for neighbor in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if neighbor not in regular:
                continue
            next_data = hole if neighbor == data else data
            state = (neighbor, next_data)
            next_steps = steps + 1
            if next_steps < best.get(state, 1 << 60):
                best[state] = next_steps
                estimate = abs(next_data[0]) + abs(next_data[1])
                heapq.heappush(queue, (next_steps + estimate, next_steps, state))
    return None


def exact_search(nodes: dict[tuple[int, int], tuple[int, int]]) -> int:
    """Find an exact solution by searching complete data-group placements."""
    positions = sorted(nodes, key=lambda position: (position[1], position[0]))
    indexes = {position: index for index, position in enumerate(positions)}
    neighbors = [
        [
            indexes[neighbor]
            for neighbor in (
                (x - 1, y),
                (x + 1, y),
                (x, y - 1),
                (x, y + 1),
            )
            if neighbor in indexes
        ]
        for x, y in positions
    ]
    groups = tuple((index,) if nodes[position][1] else () for index, position in enumerate(positions))
    capacities = tuple(nodes[position][0] for position in positions)
    amounts = tuple(nodes[position][1] for position in positions)
    start = groups
    goal_index = indexes[(max(x for x, _ in positions), min(y for _, y in positions))]
    target_index = indexes[(0, 0)]
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        state, steps = queue.popleft()
        if goal_index in state[target_index]:
            return steps
        used = [sum(amounts[item] for item in group) for group in state]
        for source, group in enumerate(state):
            if not group:
                continue
            for destination in neighbors[source]:
                if used[source] > capacities[destination] - used[destination]:
                    continue
                updated = list(state)
                updated[destination] = tuple(sorted(updated[destination] + group))
                updated[source] = ()
                candidate = tuple(updated)
                if candidate not in visited:
                    visited.add(candidate)
                    queue.append((candidate, steps + 1))
    raise ValueError


def main() -> None:
    """Main entry point.

    Count viable pairs for task one and move the goal data for task two.
    """
    nodes = parse_nodes(sys.stdin.read())
    if PART_TWO:
        answer = reduced_search(nodes)
        if answer is None:
            answer = exact_search(nodes)
    else:
        answer = viable_pairs(nodes)
    print(answer)


if __name__ == "__main__":
    main()
