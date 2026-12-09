# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2021 - Day 23, Task 2.

URL: https://adventofcode.com/2021/day/23
Author: Jose A. Romero
"""

import sys
from heapq import heappop, heappush

State = tuple[str, tuple[str, ...]]
TYPES = "ABCD"
DOORS = (2, 4, 6, 8)
STOPS = (0, 1, 3, 5, 7, 9, 10)
ENERGY = (1, 10, 100, 1000)
SHALLOW_DEPTH = 2


def clear(hall: str, start: int, end: int) -> bool:
    """Check a hallway segment, excluding its occupied starting position.

    Args:
        hall: The hallway occupants.
        start: The starting hallway coordinate.
        end: The destination hallway coordinate.

    Returns:
        Whether every traversed hallway cell is empty.
    """
    direction = 1 if end > start else -1
    return all(hall[i] == "." for i in range(start + direction, end + direction, direction))


def enter_rooms(state: State) -> list[tuple[int, State]]:
    """Generate hallway moves into clean destination rooms.

    Args:
        state: The hallway and rooms, with each room listed top to bottom.

    Returns:
        The energy and resulting state for every available homeward move.
    """
    hall, rooms = state
    moves = []
    for position, amphipod in enumerate(hall):
        if amphipod == ".":
            continue

        target = TYPES.index(amphipod)
        room = rooms[target]
        if "." not in room or any(tile not in (".", amphipod) for tile in room):
            continue

        if clear(hall, position, DOORS[target]):
            depth = room.rfind(".")
            following = list(rooms)
            following[target] = room[:depth] + amphipod + room[depth + 1 :]
            cost = (abs(position - DOORS[target]) + depth + 1) * ENERGY[target]
            moves.append((cost, (hall[:position] + "." + hall[position + 1 :], tuple(following))))

    return moves


def leave_rooms(state: State) -> list[tuple[int, State]]:
    """Generate exits for the uppermost unsettled amphipod in each room.

    Args:
        state: The hallway and rooms.

    Returns:
        The energy and state for every legal hallway stop.
    """
    hall, rooms = state
    moves = []
    for index, room in enumerate(rooms):
        if all(tile in (".", TYPES[index]) for tile in room):
            continue

        depth = next(i for i, tile in enumerate(room) if tile != ".")
        amphipod = room[depth]
        following = list(rooms)
        following[index] = room[:depth] + "." + room[depth + 1 :]
        for position in STOPS:
            if clear(hall, DOORS[index], position):
                cost = (depth + 1 + abs(DOORS[index] - position)) * ENERGY[TYPES.index(amphipod)]
                moves.append((cost, (hall[:position] + amphipod + hall[position + 1 :], tuple(following))))

    return moves


def estimate(state: State) -> int:
    """Bound remaining energy by ignoring blockers and assigning destination depths.

    Args:
        state: The current hallway and room occupants.

    Returns:
        An admissible lower bound on the remaining energy.
    """
    hall, rooms = state
    remaining = [0] * len(TYPES)
    cost = 0
    for position, amphipod in enumerate(hall):
        if amphipod != ".":
            target = TYPES.index(amphipod)
            remaining[target] += 1
            cost += (abs(position - DOORS[target]) + 1) * ENERGY[target]

    for index, room in enumerate(rooms):
        unsettled = len(room.rstrip(TYPES[index]))
        for depth, amphipod in enumerate(room[:unsettled]):
            if amphipod != ".":
                target = TYPES.index(amphipod)
                remaining[target] += 1
                cost += (depth + 2 + abs(DOORS[index] - DOORS[target])) * ENERGY[target]

    return cost + sum(count * (count - 1) // 2 * energy for count, energy in zip(remaining, ENERGY, strict=True))


def organize(text: str, *, unfold: bool = True) -> int:
    """Find the cheapest organization with A-star search over legal moves.

    Args:
        text: The initial burrow diagram.
        unfold: Whether to insert the two hidden rows into a shallow diagram.

    Returns:
        The minimum energy needed to organize every room.

    Raises:
        ValueError: If no arrangement reaches the goal.
    """
    lines = text.splitlines()
    rows = [line[3:10:2] for line in lines[2:] if len(line) > DOORS[-1] + 1 and line[3] in ".ABCD"]
    if unfold and len(rows) == SHALLOW_DEPTH:
        rows[1:1] = ["DCBA", "DBAC"]

    rooms = tuple("".join(column) for column in zip(*rows, strict=True))
    initial = lines[1][1:12], rooms
    goal = "." * 11, tuple(amphipod * len(rows) for amphipod in TYPES)
    distance = {initial: 0}
    queue = [(estimate(initial), 0, initial)]
    while queue:
        _, cost, state = heappop(queue)
        if cost != distance[state]:
            continue

        if state == goal:
            return cost

        # A move into a clean home never obstructs another amphipod and can happen first.
        for energy, following in enter_rooms(state) or leave_rooms(state):
            candidate = cost + energy
            if candidate < distance.get(following, sys.maxsize):
                distance[following] = candidate
                heappush(queue, (candidate + estimate(following), candidate, following))

    message = "No arrangement organizes every amphipod"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Unfold shallow diagrams and reuse the same search for the deeper burrow.
    """
    print(organize(sys.stdin.read()))


if __name__ == "__main__":
    main()
