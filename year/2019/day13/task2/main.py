# Copyright (c) 2026 - Jose A. Romero (jromero132)

"""Advent of Code 2019 - Day 13, Task 2.

URL: https://adventofcode.com/2019/day/13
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


BLOCK = 2
PADDLE = 3
BALL = 4
PACKET_SIZE = 3


def joystick(board: dict[tuple[int, int], int]) -> int:
    """Steer the paddle toward the ball's current horizontal position.

    Args:
        board: The last reported tile at each screen coordinate.

    Returns:
        Left, neutral or right input.
    """
    ball = next((x for (x, _), tile in board.items() if tile == BALL), 0)
    paddle = next((x for (x, _), tile in board.items() if tile == PADDLE), 0)
    return (ball > paddle) - (ball < paddle)


def arcade(program: list[int], *, free: bool = False) -> int:
    """Decode screen triples and optionally play the game with an automatic joystick.

    Args:
        program: The arcade cabinet's Intcode.
        free: Whether to enable free play and return the final score.

    Returns:
        The final block count or the free-play score.
    """
    computer = Intcode(program)
    if free:
        computer.memory[0] = 2

    board = {}
    packet = []
    score = 0
    while not computer.halted:
        value = computer.run()
        if value is None:
            if not computer.halted:
                computer.inputs.append(joystick(board))
            continue

        packet.append(value)
        if len(packet) == PACKET_SIZE:
            x, y, tile = packet
            if (x, y) == (-1, 0):
                score = tile

            else:
                board[x, y] = tile

            packet.clear()

    return score if free else sum(tile == BLOCK for tile in board.values())


def main() -> None:
    """Main entry point.

    Enable free play, follow the ball with the paddle and report the final score.
    """
    print(arcade(list(map(int, sys.stdin.read().strip().split(","))), free=True))


if __name__ == "__main__":
    main()
