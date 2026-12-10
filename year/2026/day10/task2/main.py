# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 10, Task 2.

URL: https://adventofcode.com/2026/day/10
Author: Jose A. Romero
"""

import sys
from array import array
from collections import deque
from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import combinations
from math import prod

STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))
PAIR_SIZE = 2
Point = tuple[int, int]
Moves = tuple[tuple[int, ...], ...]
Predecessors = tuple[tuple[tuple[int, ...], ...], ...]
PairTable = tuple[int, int, int, array]


@dataclass(frozen=True, slots=True)
class Room:
    """Store one isolated robot's movement graph, starting cell and shelter."""

    moves: Moves
    predecessors: Predecessors
    start: int
    shelter: int


def connected_area(floor: set[Point], start: Point) -> set[Point]:
    """Find the walkable compartment containing a robot.

    Args:
        floor: The region's traversable coordinates.
        start: The robot's initial coordinate.

    Returns:
        Every coordinate in the same connected component.
    """
    reached = {start}
    frontier = deque([start])
    while frontier:
        row, column = frontier.popleft()
        for dr, dc in STEPS:
            neighbor = row + dr, column + dc
            if neighbor in floor and neighbor not in reached:
                reached.add(neighbor)
                frontier.append(neighbor)
    return reached


def reverse_moves(moves: Moves) -> Predecessors:
    """Index every possible source cell for each direction and destination.

    Args:
        moves: Each direction's forward transition table, including blocked moves.

    Returns:
        The predecessor cells grouped by direction and destination.
    """
    result = []
    for direction in moves:
        origins = [[] for _ in direction]
        for source, destination in enumerate(direction):
            origins[destination].append(source)
        result.append(tuple(tuple(cells) for cells in origins))
    return tuple(result)


def make_room(floor: set[Point], start: Point, shelter: Point) -> Room:
    """Give compartment cells compact indices and precompute all four instructions.

    Args:
        floor: The compartment's traversable coordinates.
        start: The robot's initial coordinate.
        shelter: Its shelter coordinate.

    Returns:
        A movement graph where a blocked instruction leaves the robot in place.
    """
    points = sorted(floor)
    indices = {point: index for index, point in enumerate(points)}
    moves = tuple(
        tuple(indices.get((row + dr, column + dc), index) for index, (row, column) in enumerate(points))
        for dr, dc in STEPS
    )
    return Room(moves, reverse_moves(moves), indices[start], indices[shelter])


def parse_rooms(text: str) -> list[Room]:
    """Read the isolated robot/shelter compartments in one broadcast region.

    Args:
        text: The region's map.

    Returns:
        One movement graph per robot.

    Raises:
        ValueError: If a robot's compartment does not contain exactly one robot and shelter.
    """
    cells = {
        (row, column): cell
        for row, line in enumerate(text.splitlines())
        for column, cell in enumerate(line)
        if cell in ".@S"
    }
    floor = set(cells)
    rooms = []
    for start in sorted(point for point, cell in cells.items() if cell == "@"):
        area = connected_area(floor, start)
        shelters = [point for point in area if cells[point] == "S"]
        if len(shelters) != 1 or sum(cells[point] == "@" for point in area) != 1:
            message = "Each robot must occupy an isolated compartment with exactly one shelter"
            raise ValueError(message)
        rooms.append(make_room(area, start, shelters[0]))
    if not rooms:
        message = "A broadcast region must contain at least one robot"
        raise ValueError(message)
    return rooms


def pair_distances(left: Room, right: Room) -> array:
    """Reverse-search exact broadcast distances for every position of two robots.

    Reverse moves include both real movement and staying against a wall. Shelters are not
    absorbing states: broadcasts can move robots out of them just like any other cell.

    Args:
        left: The first robot's compartment.
        right: The second robot's compartment.

    Returns:
        A flattened distance table indexed by left cell times right size plus right cell.
        Unreachable position pairs have distance minus one.
    """
    width = len(right.moves[0])
    distances = array("i", [-1]) * (len(left.moves[0]) * width)
    goal = left.shelter * width + right.shelter
    distances[goal] = 0
    frontier = deque([goal])
    while frontier:
        state = frontier.popleft()
        first, second = divmod(state, width)
        following = distances[state] + 1
        for left_origins, right_origins in zip(left.predecessors, right.predecessors, strict=True):
            for previous_left in left_origins[first]:
                base = previous_left * width
                for previous_right in right_origins[second]:
                    previous = base + previous_right
                    if distances[previous] < 0:
                        distances[previous] = following
                        frontier.append(previous)
    return distances


def lower_bound(state: tuple[int, ...], tables: list[PairTable]) -> int | None:
    """Take the strongest exact pair distance as an admissible group-distance bound.

    Args:
        state: The current position of every robot.
        tables: The robot indices, right-hand widths and pair-distance tables.

    Returns:
        A lower bound on remaining broadcasts, or no bound if a pair cannot reach shelter.
    """
    bound = 0
    for left, right, width, distances in tables:
        distance = distances[state[left] * width + state[right]]
        if distance < 0:
            return None
        bound = max(bound, distance)
    return bound


def single_distance(room: Room) -> int:
    """Find the shortest shelter route for a region containing only one robot.

    Args:
        room: The robot's compartment.

    Returns:
        Its shortest distance to shelter.

    Raises:
        ValueError: If the shelter is unreachable.
    """
    frontier = deque([(room.start, 0)])
    seen = {room.start}
    while frontier:
        position, distance = frontier.popleft()
        if position == room.shelter:
            return distance
        for direction in room.moves:
            following = direction[position]
            if following not in seen:
                seen.add(following)
                frontier.append((following, distance + 1))
    message = "The robot cannot reach its shelter"
    raise ValueError(message)


def minimum_broadcasts(text: str) -> int:
    """A-star-search all robot positions using exact pair distances for guidance.

    Args:
        text: One broadcast region's map.

    Returns:
        The minimum broadcasts placing every robot in its shelter at the same time.

    Raises:
        ValueError: If no common instruction sequence reaches all shelters.
    """
    rooms = parse_rooms(text)
    if len(rooms) == 1:
        return single_distance(rooms[0])
    start = tuple(room.start for room in rooms)
    goal = tuple(room.shelter for room in rooms)
    tables = [
        (left, right, len(rooms[right].moves[0]), pair_distances(rooms[left], rooms[right]))
        for left, right in combinations(range(len(rooms)), PAIR_SIZE)
    ]
    estimate = lower_bound(start, tables)
    if estimate is None:
        message = "No broadcast sequence can place every robot in shelter"
        raise ValueError(message)
    if len(rooms) == PAIR_SIZE:
        return estimate
    transitions = tuple(tuple(room.moves[direction] for room in rooms) for direction in range(len(STEPS)))
    frontier = [(estimate, estimate, start)]
    best = {start: 0}
    while frontier:
        priority, remaining, state = heappop(frontier)
        distance = priority - remaining
        if distance != best[state]:
            continue
        if state == goal:
            return distance
        following_distance = distance + 1
        for direction in transitions:
            following = tuple(moves[position] for moves, position in zip(direction, state, strict=True))
            if following_distance >= best.get(following, sys.maxsize):
                continue
            bound = lower_bound(following, tables)
            if bound is not None:
                best[following] = following_distance
                heappush(frontier, (following_distance + bound, bound, following))
    message = "No broadcast sequence can place every robot in shelter"
    raise ValueError(message)


def main() -> None:
    """Main entry point.

    Multiply the minimum simultaneous-shelter broadcast count for each region.
    """
    regions = (region for region in sys.stdin.read().strip().split("\n\n") if region.strip())
    print(prod(minimum_broadcasts(region) for region in regions))


if __name__ == "__main__":
    main()
