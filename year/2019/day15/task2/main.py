# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 15, Task 2.

URL: https://adventofcode.com/2019/day/15
Author: Jose A. Romero
"""

import sys
from collections import defaultdict, deque

INPUT_OPCODE = 3
JUMP_IF_TRUE = 5


class Intcode:
    """Run a resumable Intcode computer with sparse memory and queued input."""

    def __init__(self, program: list[int], inputs: tuple[int, ...] = ()) -> None:
        """Initialize an independent computer.

        Args:
            program: The initial memory cells.
            inputs: Values queued before execution begins.
        """
        self.memory = defaultdict(int, enumerate(program))
        self.inputs = deque(inputs)
        self.pointer = 0
        self.base = 0
        self.halted = False

    def copy(self) -> Intcode:
        """Clone the complete machine state.

        Returns:
            An independently mutable computer at the same instruction.
        """
        other = Intcode([])
        other.memory = self.memory.copy()
        other.inputs = self.inputs.copy()
        other.pointer, other.base, other.halted = self.pointer, self.base, self.halted
        return other

    def address(self, offset: int) -> int:
        """Resolve a parameter's position, immediate or relative address.

        Args:
            offset: The one-based parameter position.

        Returns:
            The effective memory address.
        """
        mode = self.memory[self.pointer] // 10 ** (offset + 1) % 10
        match mode:
            case 0:
                return self.memory[self.pointer + offset]

            case 1:
                return self.pointer + offset

            case 2:
                return self.base + self.memory[self.pointer + offset]

            case _:
                message = f"Unknown parameter mode: {mode}"
                raise ValueError(message)

    def arithmetic(self, opcode: int) -> None:
        """Execute arithmetic and comparison instructions.

        Args:
            opcode: The current operation number.
        """
        left, right = self.memory[self.address(1)], self.memory[self.address(2)]
        match opcode:
            case 1:
                value = left + right

            case 2:
                value = left * right

            case 7:
                value = int(left < right)

            case 8:
                value = int(left == right)

            case _:
                message = f"Unknown arithmetic opcode: {opcode}"
                raise ValueError(message)

        self.memory[self.address(3)] = value
        self.pointer += 4

    def execute(self, opcode: int) -> int | None:
        """Execute one instruction, returning an output only when one is emitted.

        Args:
            opcode: The current operation number.

        Returns:
            An emitted value, or no output.
        """
        match opcode:
            case 1 | 2 | 7 | 8:
                self.arithmetic(opcode)

            case 3:
                self.memory[self.address(1)] = self.inputs.popleft()
                self.pointer += 2

            case 4:
                value = self.memory[self.address(1)]
                self.pointer += 2
                return value

            case 5 | 6:
                condition = self.memory[self.address(1)] != 0
                self.pointer = (
                    self.memory[self.address(2)] if condition == (opcode == JUMP_IF_TRUE) else self.pointer + 3
                )

            case 9:
                self.base += self.memory[self.address(1)]
                self.pointer += 2

            case 99:
                self.halted = True

            case _:
                message = f"Unknown Intcode opcode: {opcode}"
                raise ValueError(message)

        return None

    def run(self, inputs: tuple[int, ...] = ()) -> int | None:
        """Resume until output, an unavailable input or a halt.

        Args:
            inputs: Additional values appended to the input queue.

        Returns:
            The next output, or no value when blocked or halted.
        """
        self.inputs.extend(inputs)
        while not self.halted:
            opcode = self.memory[self.pointer] % 100
            if opcode == INPUT_OPCODE and not self.inputs:
                return None

            value = self.execute(opcode)
            if value is not None:
                return value

        return None


MOVES = {1: -1j, 2: 1j, 3: -1, 4: 1}
OXYGEN = 2


def explore(program: list[int]) -> tuple[dict[complex, int], complex, int]:
    """Explore the maze with a breadth-first frontier of cloned droid states.

    Args:
        program: The repair droid's Intcode.

    Returns:
        The mapped tile statuses, oxygen location and its shortest distance.

    Raises:
        ValueError: If no oxygen system can be reached.
    """
    tiles = {0j: 1}
    frontier = deque([(0j, 0, Intcode(program))])
    oxygen, distance = None, 0
    while frontier:
        position, steps, computer = frontier.popleft()
        for command, direction in MOVES.items():
            neighbor = position + direction
            if neighbor in tiles:
                continue

            following = computer.copy()
            status = following.run((command,))
            if status is None:
                message = "The droid must report a status after each movement command"
                raise ValueError(message)

            tiles[neighbor] = status
            if status:
                frontier.append((neighbor, steps + 1, following))

            if status == OXYGEN:
                oxygen, distance = neighbor, steps + 1

    if oxygen is None:
        message = "No oxygen system is reachable"
        raise ValueError(message)

    return tiles, oxygen, distance


def fill_time(tiles: dict[complex, int], oxygen: complex) -> int:
    """Spread oxygen one open passage per minute from the oxygen system.

    Args:
        tiles: The fully explored maze.
        oxygen: The oxygen system's coordinate.

    Returns:
        The last minute at which a reachable tile fills.
    """
    frontier = deque([(oxygen, 0)])
    seen = {oxygen}
    minutes = 0
    while frontier:
        position, minutes = frontier.popleft()
        for direction in MOVES.values():
            neighbor = position + direction
            if tiles.get(neighbor, 0) and neighbor not in seen:
                seen.add(neighbor)
                frontier.append((neighbor, minutes + 1))
    return minutes


def main() -> None:
    """Main entry point.

    Reuse the complete droid map and spread oxygen to the farthest open passage.
    """
    tiles, oxygen, _ = explore(list(map(int, sys.stdin.read().strip().split(","))))
    print(fill_time(tiles, oxygen))


if __name__ == "__main__":
    main()
