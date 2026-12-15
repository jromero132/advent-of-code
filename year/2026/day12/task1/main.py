# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2026 - Day 12, Task 1.

URL: https://adventofcode.com/2026/day/12
Author: Jose A. Romero
"""

import heapq
import re
import sys
from collections import deque

type Port = tuple[str, int]
type Summary = dict[Port, dict[Port, int]]
type Node = tuple[int, int, Port]
type Graph = dict[Node, list[tuple[Node, int]]]

STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))
NEIGHBORS = {"T": (-1, 0, "B"), "B": (1, 0, "T"), "L": (0, -1, "R"), "R": (0, 1, "L")}
EXPANSIONS = 8


def parse_rooms(text: str) -> dict[str, tuple[list[str], list[str]]]:
    """Read each room's recursive and mundane diagrams.

    Args:
        text: The complete workshop schematic.

    Returns:
        A mapping from room names to their recursive and mundane grids, respectively.
    """
    blocks = re.split(r"\n\s*\n", text.strip())
    return {
        header.split('"')[1]: (recursive.splitlines(), mundane.splitlines())
        for header, recursive, mundane in zip(blocks[::3], blocks[1::3], blocks[2::3], strict=True)
    }


def mundane_summary(grid: list[str]) -> Summary:
    """Find shortest paths between reachable doors of one mundane room.

    Args:
        grid: The mundane room's grid of walls and empty spaces.

    Returns:
        A mapping from each connected door to its reachable doors and their distances.
        Doors that cannot reach another door are omitted.
    """
    size = len(grid)
    doors = {
        **{("T", x): (0, x) for x, cell in enumerate(grid[0]) if cell == "."},
        **{("B", x): (size - 1, x) for x, cell in enumerate(grid[-1]) if cell == "."},
        **{("L", y): (y, 0) for y in range(size) if grid[y][0] == "."},
        **{("R", y): (y, size - 1) for y in range(size) if grid[y][-1] == "."},
    }
    summary: Summary = {}
    for door, start in doors.items():
        distances = {start: 0}
        queue = deque([start])
        while queue:
            row, column = queue.popleft()
            for dr, dc in STEPS:
                position = (row + dr, column + dc)
                y, x = position
                if 0 <= y < size and 0 <= x < size and grid[y][x] == "." and position not in distances:
                    distances[position] = distances[row, column] + 1
                    queue.append(position)
        paths = {
            other: distances[position] for other, position in doors.items() if other != door and position in distances
        }
        if paths:
            summary[door] = paths
    return summary


def room_graph(pattern: list[str], summaries: dict[str, Summary], child_size: int) -> tuple[Graph, dict[Node, Port]]:
    """Connect the summarized children and identify the parent's boundary doors.

    Args:
        pattern: The parent room's grid of child room names.
        summaries: The boundary-door distances for each type of child room.
        child_size: The side length of an expanded child room.

    Returns:
        The graph of child doors and a mapping from boundary nodes to parent doors.
    """
    size = len(pattern)
    graph: Graph = {}
    boundary: dict[Node, Port] = {}
    for row, line in enumerate(pattern):
        for column, name in enumerate(line):
            for door, paths in summaries[name].items():
                side, position = door
                node = (row, column, door)
                graph[node] = [((row, column, other), distance) for other, distance in paths.items()]

                if side == "T" and row == 0:
                    boundary[node] = ("T", column * child_size + position)

                elif side == "B" and row == size - 1:
                    boundary[node] = ("B", column * child_size + position)

                elif side == "L" and column == 0:
                    boundary[node] = ("L", row * child_size + position)

                elif side == "R" and column == size - 1:
                    boundary[node] = ("R", row * child_size + position)

    for (row, column, (side, position)), edges in graph.items():
        dr, dc, opposite = NEIGHBORS[side]
        neighbor = (row + dr, column + dc, (opposite, position))
        if neighbor in graph:
            edges.append((neighbor, 1))
    return graph, boundary


def shortest_paths(graph: Graph, starts: list[Node]) -> dict[Node, int]:
    """Run Dijkstra's algorithm from one or more doors.

    Args:
        graph: The weighted graph of connected doors.
        starts: The doors from which a path can begin at zero cost.

    Returns:
        The shortest distance from any starting door to each reachable node.
    """
    distances = dict.fromkeys(starts, 0)
    queue = [(0, start) for start in starts]
    heapq.heapify(queue)
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue

        for neighbor, cost in graph[node]:
            new_distance = distance + cost
            if neighbor not in distances or new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))
    return distances


def recursive_summary(pattern: list[str], summaries: dict[str, Summary], child_size: int) -> Summary:
    """Summarize paths through a recursively expanded room.

    Args:
        pattern: The parent room's grid of child room names.
        summaries: The boundary-door distances for each type of child room.
        child_size: The side length of an expanded child room.

    Returns:
        A mapping from each connected boundary door to its reachable doors and distances.
    """
    graph, boundary = room_graph(pattern, summaries, child_size)
    summary: Summary = {}
    for node, door in boundary.items():
        distances = shortest_paths(graph, [node])
        paths = {
            other: distances[target] for target, other in boundary.items() if target != node and target in distances
        }
        if paths:
            summary[door] = paths
    return summary


def solve(rooms: dict[str, tuple[list[str], list[str]]], expansions: int) -> int:
    """Find the shortest left-to-right path after the requested recursive expansions.

    Args:
        rooms: The recursive and mundane grids for each room type.
        expansions: The number of recursive expansions after the initial deployment of room T.

    Returns:
        The fewest steps between the workshop's left and right boundaries.

    Raises:
        ValueError: If no path connects the left and right boundaries.
    """
    size = len(rooms["T"][0])
    summaries = {name: mundane_summary(mundane) for name, (_, mundane) in rooms.items()}
    for _ in range(expansions):
        summaries = {name: recursive_summary(recursive, summaries, size) for name, (recursive, _) in rooms.items()}
        size *= len(rooms["T"][0])

    graph, boundary = room_graph(rooms["T"][0], summaries, size)
    starts = [node for node, (side, _) in boundary.items() if side == "L"]
    distances = shortest_paths(graph, starts)
    return min(distances[node] for node, (side, _) in boundary.items() if side == "R" and node in distances)


def main() -> None:
    """Main entry point.

    Read the schematic and print the fewest steps across the expanded workshop.

    Approach:
        The workshop is too large to draw in full. Instead, treat each room like a box with
        doors: record the shortest distance between each pair of doors that can reach each
        other. Then we can use those distances without storing the paths inside the room.

        First, use BFS to find these distances in each small mundane room. A door that cannot
        reach another door is a dead end, so it is not needed in a path across the workshop.

        Next, make a graph for each bigger room using its children's door summaries. Each
        useful child door is a node. Connect doors within a child using their saved distance;
        connect touching doors of neighboring children with an edge costing one step.
        Run Dijkstra from each door on the bigger room's outside boundary to summarize its
        shortest paths. The graph allows a path to leave and later reenter a child.

        Repeat this process eight times, always building from the previous summaries. This
        works from small rooms to bigger rooms; it never creates the full expanded map.
        Room types are reused, so each type only needs one summary per expansion level.

        Finally, build one graph for the initial room T. Start Dijkstra at every useful
        left-edge door with distance zero and choose the smallest distance to a right-edge
        door. For the current puzzle input, this graph has 610 nodes; 482 are reachable
        from its left edge. These counts can differ for other inputs.

    Complexity:
        Let K be the number of room types, N the side length of each input diagram, E the number of
        recursive expansions, and B the maximum number of retained boundary doors in any summary
        across those levels (use at least 1 for the bound). A parent graph has O(N^2 B) nodes and
        O(N^2 B^2) edges, with at most O(N B) boundary doors requiring Dijkstra runs.

        Time: O(K N^2 + K (E + 1) N^3 B^3 log(N B + 1)).
        Space: O(K N^2 + (K + N^2) B^2).

        B depends on the input and can grow as rooms expand; it is not generally limited to four.
        For this puzzle input, K = 36, N = 19, E = 8, and B never exceeds 4.
    """
    print(solve(parse_rooms(sys.stdin.read()), EXPANSIONS))


if __name__ == "__main__":
    main()
